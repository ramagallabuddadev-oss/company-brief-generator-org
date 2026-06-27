export function LoadingState({ companyName }) {
  return (
    <section className="status-panel" aria-live="polite">
      <p className="eyebrow">Generating brief</p>
      <h2>{companyName ? `Working on ${companyName}` : "Working on your brief"}</h2>
      <ul className="progress-list">
        <li>Finding recent public news</li>
        <li>Identifying key developments</li>
        <li>Preparing partner talking points</li>
      </ul>
    </section>
  );
}
