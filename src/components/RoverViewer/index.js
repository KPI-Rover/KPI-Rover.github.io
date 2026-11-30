import React from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './styles.module.css';

/**
 * Інтерактивна 3D-модель ровера (three.js).
 * <RoverViewer src="/models/kpi-rover.glb" height={520} />
 */
export default function RoverViewer({src = '/models/kpi-rover.glb', height = 520}) {
  const url = useBaseUrl(src);
  return (
    <BrowserOnly fallback={<div className={styles.frame} style={{height}} />}>
      {() => {
        const Viewer = require('./Viewer').default;
        return <Viewer url={url} height={height} />;
      }}
    </BrowserOnly>
  );
}
