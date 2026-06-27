import { useState } from "react";

import { generateBrief } from "./services/api";
import { BriefView } from "./components/BriefView";
import { ErrorState } from "./components/ErrorState";
import { LoadingState } from "./components/LoadingState";
import { SearchForm } from "./components/SearchForm";

const REQUEST_STATUS = {
  IDLE: "idle",
  LOADING: "loading",
  SUCCESS: "success",
  ERROR: "error",
};

export default function App() {
  const [companyName, setCompanyName] = useState("");
  const [status, setStatus] = useState(REQUEST_STATUS.IDLE);
  const [brief, setBrief] = useState(null);
  const [errorMessage, setErrorMessage] = useState("");

  const isLoading = status === REQUEST_STATUS.LOADING;

  async function handleGenerateBrief(event) {
    event.preventDefault();

    const normalizedCompanyName = companyName.trim();
    if (!normalizedCompanyName) {
      setStatus(REQUEST_STATUS.ERROR);
      setErrorMessage("Please enter a company name.");
      return;
    }

    setStatus(REQUEST_STATUS.LOADING);
    setErrorMessage("");
    setBrief(null);

    try {
      const generatedBrief = await generateBrief(normalizedCompanyName);
      setBrief(generatedBrief);
      setStatus(REQUEST_STATUS.SUCCESS);
    } catch (error) {
      setStatus(REQUEST_STATUS.ERROR);
      setErrorMessage(
        error instanceof Error
          ? error.message
          : "Something went wrong while generating the brief."
      );
    }
  }

  return (
    <main className="app-shell">
      <section className="hero-panel" aria-labelledby="app-title">
        <SearchForm
          companyName={companyName}
          isLoading={isLoading}
          onCompanyNameChange={setCompanyName}
          onSubmit={handleGenerateBrief}
        />
      </section>

      {status === REQUEST_STATUS.IDLE && (
        <section className="empty-state" aria-label="Getting started">
          <h2>Start with a company name</h2>
          <p>
            Search for a client, prospect, or public company to generate a
            partner-ready brief.
          </p>
        </section>
      )}

      {status === REQUEST_STATUS.LOADING && (
        <LoadingState companyName={companyName.trim()} />
      )}

      {status === REQUEST_STATUS.ERROR && (
        <ErrorState message={errorMessage} />
      )}

      {status === REQUEST_STATUS.SUCCESS && brief && (
        <BriefView brief={brief} />
      )}
    </main>
  );
}
