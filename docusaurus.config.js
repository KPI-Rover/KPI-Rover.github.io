// @ts-check
// `@type` JSDoc annotations allow editor autocompletion and type checking
// (when paired with `@ts-check`).
// There are various equivalent ways to declare your Docusaurus config.
// See: https://docusaurus.io/docs/api/docusaurus-config

import {themes as prismThemes} from 'prism-react-renderer';

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'KPI Rover',
  tagline: 'Розробка роботізованої платформи',
  favicon: 'img/logo.ico',

  // Set the production url of your site here
  url: 'https://kpi-rover.github.io/',
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<projectName>/'
  baseUrl: '/',

  // GitHub pages deployment config.
  // If you aren't using GitHub pages, you don't need these.
  organizationName: 'kpi-rover', // Usually your GitHub org/user name.
  projectName: 'KPI-Rover.github.io', // Usually your repo name.
  deploymentBranch: 'deploy',

  onBrokenLinks: 'throw',
  markdown: {
    hooks: {
      onBrokenMarkdownLinks: 'warn',
    },
  },

  // Even if you don't use internationalization, you can use this field to set
  // useful metadata like html lang. For example, if your site is Chinese, you
  // may want to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'uk-UA',
    locales: ['uk-UA', 'en'],
    localeConfigs: {
      'uk-UA': {label: 'Українська', htmlLang: 'uk-UA'},
      en: {label: 'English', htmlLang: 'en'},
    },
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: './sidebars.js',
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      // Replace with your project's social card
      image: 'img/logo.png',
      navbar: {
        title: 'KPI Rover',
        logo: {
          alt: 'KPI Rover',
          src: 'img/logo.png',
        },
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'projectSidebar',
            position: 'left',
            label: 'Проєкт',
          },
          {
            type: 'docSidebar',
            sidebarId: 'tutorialSidebar',
            position: 'left',
            label: 'Платформа',
          },
          {
            type: 'html',
            position: 'left',
            className: 'navbar-ukraine',
            value:
              '<img src="/img/ua-flag.svg" alt="" width="30" height="20" /><span>Stand with Ukraine</span>',
          },
          {type: 'localeDropdown', position: 'right'},
          {
            href: 'https://github.com/KPI-Rover',
            label: 'GitHub',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Спільнота',
            items: [
              {
                label: 'GitHub',
                href: 'https://github.com/KPI-Rover',
              },
              {
                label: 'Приєднатись до проєкту',
                href: 'https://github.com/orgs/KPI-Rover/discussions/11#discussion-7336225',
              },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} KPI Rover, Inc. Built with Docusaurus.`,
      },
      prism: {
        theme: prismThemes.github,
        darkTheme: prismThemes.dracula,
      },
    }),
};

export default config;
