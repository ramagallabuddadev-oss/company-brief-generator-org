export function ErrorState({ message }) {
  return (
    <section className="status-panel status-panel--error" role="alert">
      <p className="eyebrow">Unable to generate brief</p>
      <h2>Something needs attention</h2>
      <p>{message}</p>
    </section>
  );
}
