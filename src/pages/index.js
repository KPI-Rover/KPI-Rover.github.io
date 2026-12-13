import {Redirect} from '@docusaurus/router';
import useBaseUrl from '@docusaurus/useBaseUrl';

// The site has no separate landing page: the root opens "About the project".
// useBaseUrl keeps the locale prefix, so /en/ goes to /en/docs/project/intro.
export default function Home() {
  return <Redirect to={useBaseUrl('/docs/project/intro')} />;
}
