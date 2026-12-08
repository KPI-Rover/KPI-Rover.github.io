import React, {useEffect, useRef, useState} from 'react';
import * as THREE from 'three';
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import clsx from 'clsx';
import styles from './styles.module.css';

// Назви вузлів збірки (як у Fusion) -> підписи для користувача
const NAMES = [
  [/^Motor/, 'Мотор-модуль (JGB37-520 + кронштейн + колесо)', 'Motor module (JGB37-520 + bracket + wheel)'],
  [/^L298N/, 'Драйвер моторів L298N', 'L298N motor driver'],
  [/^Battery/, 'Акумулятор 4×21700 у корпусі', 'Battery 4×21700 in case'],
  [/^Plywood-A5/, 'Плита L1 (фанера 6 мм)', 'Plate L1 (6 mm plywood)'],
  [/^Plywood-2/, 'Плита L2 (фанера 3 мм)', 'Plate L2 (3 mm plywood)'],
  [/^Plywood-3/, 'Плита L3 (фанера 3 мм)', 'Plate L3 (3 mm plywood)'],
  [/^Fasteners/, 'Кріплення', 'Fasteners'],
  [/^Power/, 'Живлення: розподільник SPL-82 і тумблер', 'Power: SPL-82 splitter and switch'],
  [/^Chassis controller/, 'Контролер шасі', 'Chassis controller'],
  [/^RASPBERRY/, 'Raspberry Pi 5 з кулером', 'Raspberry Pi 5 with cooler'],
  [/^Pi HATs/, 'M.2 HAT+ і Power HAT', 'M.2 HAT+ and Power HAT'],
  [/^Columns L1-L2/, 'Колони L1–L2 (M3×50)', 'Columns L1–L2 (M3×50)'],
  [/^Columns L2-L3/, 'Колони L2–L3 (M3×50 + M3×30)', 'Columns L2–L3 (M3×50 + M3×30)'],
  [/^rpilidar/, 'LiDAR RPLIDAR C1', 'RPLIDAR C1 LiDAR'],
];
// three.js санітизує імена вузлів (пробіли -> _), повертаємо пробіли
const norm = (n) => n.replace(/_/g, ' ');
const nice = (n, lang) => {
  const m = NAMES.find(([re]) => re.test(norm(n)));
  return m ? m[lang === 'en' ? 2 : 1] : norm(n);
};

const UI = {
  uk: {
    loading: 'Завантаження 3D-моделі…',
    failed: 'Не вдалося завантажити 3D-модель',
    hint: 'ЛКМ — обертати · колесо — масштаб · ПКМ — зсув',
    all: 'Усі шари',
    explode: 'Розібрати',
    assemble: 'Зібрати',
    rotate: 'Автоповорот',
  },
  en: {
    loading: 'Loading 3D model…',
    failed: 'Failed to load the 3D model',
    hint: 'Left drag — rotate · wheel — zoom · right drag — pan',
    all: 'All levels',
    explode: 'Explode',
    assemble: 'Assemble',
    rotate: 'Auto-rotate',
  },
};

const LEVELS = [
  ['Level-1', 'L1 — шасі', 'L1 — chassis'],
  ['Level-2', 'L2 — Raspberry Pi', 'L2 — Raspberry Pi'],
  ['Level-3', 'L3 — LiDAR', 'L3 — LiDAR'],
];

// Розліт у метрах (Y — вгору) при explode = 1
const LEVEL_LIFT = {'Level-1': 0, 'Level-2': 0.12, 'Level-3': 0.26};
function groupOffset(rawName, level, center) {
  const name = norm(rawName);
  const v = new THREE.Vector3(0, LEVEL_LIFT[level] || 0, 0);
  if (/^Motor/.test(name)) {
    const r = new THREE.Vector3(center.x, 0, center.z).normalize();
    v.addScaledVector(r, 0.08);
  } else if (/^Battery/.test(name)) v.y -= 0.1;
  else if (/^(L298N|Power|Chassis controller)/.test(name)) v.y += 0.05;
  else if (/^Columns/.test(name)) v.y -= 0.06;
  else if (/^RASPBERRY/.test(name)) v.y += 0.03;
  else if (/^Pi HATs/.test(name)) v.y += 0.07;
  else if (/^rpilidar/.test(name)) v.y += 0.05;
  return v;
}

export default function Viewer({url, height, lang = 'uk'}) {
  const t = UI[lang] || UI.uk;
  const mountRef = useRef(null);
  const api = useRef({});
  const [status, setStatus] = useState(t.loading);
  const [hover, setHover] = useState(null);
  const [explode, setExplode] = useState(0);
  const [rotate, setRotate] = useState(true);
  const [visible, setVisible] = useState({'Level-1': true, 'Level-2': true, 'Level-3': true});

  useEffect(() => {
    const mount = mountRef.current;
    const renderer = new THREE.WebGLRenderer({antialias: true, alpha: true});
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.domElement.className = styles.canvas;
    mount.appendChild(renderer.domElement);

    const scene = new THREE.Scene();
    scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8a8a, 2.2));
    const sun = new THREE.DirectionalLight(0xffffff, 2.2);
    sun.position.set(1, 2, 1.5);
    scene.add(sun);
    const fill = new THREE.DirectionalLight(0xffffff, 0.8);
    fill.position.set(-1.5, 0.5, -1);
    scene.add(fill);

    const camera = new THREE.PerspectiveCamera(35, 1, 0.01, 20);
    camera.position.set(0.45, 0.35, 0.55);
    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.autoRotate = true;
    controls.autoRotateSpeed = 1.2;

    const groups = []; // {obj, name, level, base: Vector3, offsetLocal: Vector3}
    const levelNodes = {};
    let model = null;
    let explodeNow = 0;
    let explodeTarget = 0;
    let fitting = false; // плавне кадрування видимих деталей після розбору чи зміни шарів

    const distFor = (r) => (r / Math.sin(THREE.MathUtils.degToRad(camera.fov / 2))) * 0.95;
    // Сфера, що охоплює видимі вузли при заданому ступені розбору
    const fitSphere = (k) => {
      const box = new THREE.Box3();
      for (const g of groups) {
        if (!levelNodes[g.level] || levelNodes[g.level].visible) {
          box.union(g.box0.clone().translate(g.offsetWorld.clone().multiplyScalar(k)));
        }
      }
      return box.isEmpty() ? null : box.getBoundingSphere(new THREE.Sphere());
    };
    const stepFit = () => {
      const sph = fitSphere(explodeTarget);
      if (!sph) return false;
      controls.target.lerp(sph.center, 0.12);
      const dir = camera.position.clone().sub(controls.target);
      const d = dir.length();
      const want = distFor(sph.radius);
      dir.setLength(d + (want - d) * 0.12);
      camera.position.copy(controls.target).add(dir);
      return controls.target.distanceTo(sph.center) > 1e-4 || Math.abs(want - d) > 1e-4;
    };
    controls.addEventListener('start', () => (fitting = false));

    const resize = () => {
      const w = mount.clientWidth;
      const h = mount.clientHeight;
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    };
    const ro = new ResizeObserver(resize);
    ro.observe(mount);
    resize();

    new GLTFLoader().load(
      url,
      (gltf) => {
        model = gltf.scene;
        model.traverse((o) => {
          if (o.isMesh) {
            o.geometry.computeVertexNormals();
            o.material = o.material.clone();
          }
          if (o.userData && o.userData.level) {
            groups.push({obj: o, name: o.name, level: o.userData.level});
          }
          if (/^Level-\d$/.test(o.name)) levelNodes[o.name] = o;
        });
        scene.add(model);
        model.updateMatrixWorld(true);
        for (const g of groups) {
          const c = new THREE.Box3().setFromObject(g.obj).getCenter(new THREE.Vector3());
          const off = groupOffset(g.name, g.level, c);
          // зсув задається у світі; переводимо в локальні координати (квантований вузол масштабує)
          const s = g.obj.parent.getWorldScale(new THREE.Vector3()).x;
          g.base = g.obj.position.clone();
          g.box0 = new THREE.Box3().setFromObject(g.obj);
          g.offsetWorld = off.clone();
          g.offsetLocal = off.divideScalar(s);
        }
        const sphere = new THREE.Box3().setFromObject(model).getBoundingSphere(new THREE.Sphere());
        controls.target.copy(sphere.center);
        const dist = distFor(sphere.radius);
        camera.position.copy(sphere.center).add(new THREE.Vector3(0.62, 0.42, 0.66).normalize().multiplyScalar(dist));
        controls.update();
        setStatus(null);
      },
      (e) => {
        if (e.total) setStatus(`${t.loading} ${Math.round((e.loaded / e.total) * 100)}%`);
      },
      () => setStatus(t.failed),
    );

    // Підсвічування деталі під курсором
    const ray = new THREE.Raycaster();
    const ptr = new THREE.Vector2();
    let hovered = null;
    let pending = false;
    const setHighlight = (g, on) => {
      g.obj.traverse((o) => {
        if (o.isMesh) o.material.emissive.setHex(on ? 0x2a4a7a : 0x000000);
      });
    };
    const pick = () => {
      pending = false;
      if (!model) return;
      ray.setFromCamera(ptr, camera);
      const hit = ray.intersectObject(model, true).find((h) => h.object.visible && isShown(h.object));
      let g = null;
      if (hit) {
        let o = hit.object;
        while (o && !(o.userData && o.userData.level)) o = o.parent;
        g = groups.find((x) => x.obj === o) || null;
      }
      if (g !== hovered) {
        if (hovered) setHighlight(hovered, false);
        if (g) setHighlight(g, true);
        hovered = g;
        setHover(g ? nice(g.name, lang) : null);
      }
    };
    const isShown = (o) => {
      for (let p = o; p; p = p.parent) if (!p.visible) return false;
      return true;
    };
    const onMove = (e) => {
      const r = renderer.domElement.getBoundingClientRect();
      ptr.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
      if (!pending) {
        pending = true;
        requestAnimationFrame(pick);
      }
    };
    const onLeave = () => {
      if (hovered) setHighlight(hovered, false);
      hovered = null;
      setHover(null);
    };
    renderer.domElement.addEventListener('pointermove', onMove);
    renderer.domElement.addEventListener('pointerleave', onLeave);

    let onScreen = true;
    const io = new IntersectionObserver(([e]) => (onScreen = e.isIntersecting));
    io.observe(mount);

    let raf;
    const loop = () => {
      raf = requestAnimationFrame(loop);
      if (!onScreen) return;
      if (Math.abs(explodeTarget - explodeNow) > 1e-4) {
        explodeNow += (explodeTarget - explodeNow) * 0.15;
        for (const g of groups) g.obj.position.copy(g.base).addScaledVector(g.offsetLocal, explodeNow);
      }
      if (fitting) fitting = stepFit();
      controls.update();
      renderer.render(scene, camera);
    };
    loop();

    api.current = {
      setExplode: (k) => {
        if (k !== explodeTarget) fitting = true;
        explodeTarget = k;
      },
      setRotate: (r) => {
        controls.autoRotate = r;
      },
      setVisible: (v) => {
        for (const [k, n] of Object.entries(levelNodes)) n.visible = v[k] !== false;
        fitting = true;
      },
    };

    return () => {
      cancelAnimationFrame(raf);
      ro.disconnect();
      io.disconnect();
      controls.dispose();
      renderer.domElement.removeEventListener('pointermove', onMove);
      renderer.domElement.removeEventListener('pointerleave', onLeave);
      scene.traverse((o) => {
        if (o.isMesh) {
          o.geometry.dispose();
          o.material.dispose();
        }
      });
      renderer.dispose();
      mount.removeChild(renderer.domElement);
    };
  }, [url]);

  // Тіла ефектів у фігурних дужках: значення, яке повертає ефект, React вважає функцією очищення
  useEffect(() => {
    api.current.setExplode?.(explode);
  }, [explode, status]);
  useEffect(() => {
    api.current.setRotate?.(rotate);
  }, [rotate, status]);
  useEffect(() => {
    api.current.setVisible?.(visible);
  }, [visible, status]);

  const only = (lvl) => setVisible({'Level-1': false, 'Level-2': false, 'Level-3': false, [lvl]: true});
  const all = () => setVisible({'Level-1': true, 'Level-2': true, 'Level-3': true});
  const allOn = Object.values(visible).every(Boolean);

  return (
    <div className={styles.wrap}>
      <div className={styles.frame} style={{height}} ref={mountRef}>
        {status && <div className={styles.status}>{status}</div>}
        {hover && <div className={styles.label}>{hover}</div>}
        <div className={styles.hint}>{t.hint}</div>
      </div>
      <div className={styles.controls}>
        <div className={styles.group}>
          <button type="button" className={clsx(styles.btn, allOn && styles.active)} onClick={all}>
            {t.all}
          </button>
          {LEVELS.map(([k, uk, en]) => (
            <button
              key={k}
              type="button"
              className={clsx(styles.btn, !allOn && visible[k] && styles.active)}
              onClick={() => only(k)}>
              {lang === 'en' ? en : uk}
            </button>
          ))}
        </div>
        <label className={styles.group}>
          {t.explode}
          <input
            className={styles.slider}
            type="range"
            min="0"
            max="1"
            step="0.01"
            value={explode}
            onChange={(e) => setExplode(parseFloat(e.target.value))}
          />
        </label>
        <button type="button" className={styles.btn} onClick={() => setExplode(explode > 0.5 ? 0 : 1)}>
          {explode > 0.5 ? t.assemble : t.explode}
        </button>
        <label className={styles.group}>
          <input type="checkbox" checked={rotate} onChange={(e) => setRotate(e.target.checked)} />
          {t.rotate}
        </label>
      </div>
    </div>
  );
}
