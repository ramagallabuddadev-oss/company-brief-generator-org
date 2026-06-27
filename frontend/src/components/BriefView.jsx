function formatDate(value) {
  if (!value) {
    return "Date unavailable";
  }

  return new Intl.DateTimeFormat("en", {
    month: "short",
    day: "numeric",
    year: "numeric",
  }).format(new Date(value));
}


function BriefSection({ title, items }) {
  if (!items?.length) {
    return null;
  }

  return (
    <section className="brief-section">
      <h3>{title}</h3>
      <div className="brief-section__items">
        {items.map((item, index) => (
          <article className="brief-item" key={`${title}-${index}`}>
            <h4>{item.title}</h4>
            <p>{item.summary}</p>
          </article>
        ))}
      </div>
    </section>
  );
}


function SourceArticles({ sources }) {
  if (!sources?.length) {
    return null;
  }

  return (
    <section className="brief-section">
      <h3>Source Articles</h3>
      <div className="source-list">
        {sources.map((source) => (
          <article className="source-item" key={source.id}>
            <a href={source.url} target="_blank" rel="noreferrer">
              {source.title}
            </a>
            <p>
              {source.source} · {formatDate(source.published_at)}
            </p>
          </article>
        ))}
      </div>
    </section>
  );
}


export function BriefView({ brief }) {
  return (
    <section className="brief-view" aria-label={`${brief.company_name} brief`}>
      <header className="brief-header">
        <div>
          <p className="eyebrow">Generated brief</p>
          <h2>{brief.company_name}</h2>
        </div>
        <dl className="brief-meta">
          <div>
            <dt>Generated</dt>
            <dd>{formatDate(brief.generated_at)}</dd>
          </div>
          <div>
            <dt>Sources</dt>
            <dd>{brief.article_count}</dd>
          </div>
          <div>
            <dt>Window</dt>
            <dd>{brief.date_range_days} days</dd>
          </div>
        </dl>
      </header>

      {!!brief.warnings?.length && (
        <div className="brief-warning" role="note">
          {brief.warnings.map((warning) => (
            <p key={warning}>{warning}</p>
          ))}
        </div>
      )}

      {!!brief.executive_summary?.length && (
        <section className="brief-section">
          <h3>Executive Summary</h3>
          <ul className="summary-list">
            {brief.executive_summary.map((summary) => (
              <li key={summary}>{summary}</li>
            ))}
          </ul>
        </section>
      )}

      <BriefSection title="Key Developments" items={brief.key_developments} />
      <BriefSection
        title="Business Implications"
        items={brief.business_implications}
      />

      {!!brief.recommended_talking_points?.length && (
        <section className="brief-section">
          <h3>Recommended Talking Points</h3>
          <ol className="talking-points">
            {brief.recommended_talking_points.map((point) => (
              <li key={point}>{point}</li>
            ))}
          </ol>
        </section>
      )}

      <SourceArticles sources={brief.sources} />
    </section>
  );
}
