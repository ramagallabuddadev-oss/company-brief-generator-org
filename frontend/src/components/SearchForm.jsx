export function SearchForm({
  companyName,
  isLoading,
  onCompanyNameChange,
  onSubmit,
}) {
  return (
    <form className="search-form" onSubmit={onSubmit}>
      <div className="search-form__header">
        <p className="eyebrow">Partner preparation tool</p>
        <h1 id="app-title">Company Brief Generator</h1>
        <p>
          Turn recent public news into a concise, source-backed briefing for
          client conversations.
        </p>
      </div>

      <label className="search-form__label" htmlFor="company-name">
        Company name
      </label>
      <div className="search-form__controls">
        <input
          id="company-name"
          name="companyName"
          type="text"
          value={companyName}
          placeholder="e.g., Tesla"
          autoComplete="organization"
          disabled={isLoading}
          onChange={(event) => onCompanyNameChange(event.target.value)}
        />
        <button type="submit" disabled={isLoading || !companyName.trim()}>
          {isLoading ? "Generating..." : "Generate Brief"}
        </button>
      </div>
    </form>
  );
}
