import { useState, useEffect } from 'react';
import { Header } from './components/Header';
import { UploadSection } from './components/UploadSection';
import { ResultsSection } from './components/ResultsSection';
import { getAvailableEngines, diarizeAudio } from './api/diarization';
import type { EngineInfo, DiarizationResponse } from './types';
import './App.css';

function App() {
  const [engines, setEngines] = useState<EngineInfo[]>([]);
  const [selectedEngine, setSelectedEngine] = useState<string>('assemblyai');
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<DiarizationResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    getAvailableEngines()
      .then((data) => {
        const filteredEngines = data.engines.filter(
          (engine) => engine.id === 'assemblyai' || engine.id === 'gladia'
        );
        setEngines(filteredEngines);
        if (filteredEngines.length > 0) {
          setSelectedEngine(filteredEngines[0].id);
        }
      })
      .catch((err) => {
        console.error('Failed to load engines:', err);
      });
  }, []);

  const handleFileUpload = async (file: File) => {
    setIsLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await diarizeAudio(file, selectedEngine);
      setResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setIsLoading(false);
    }
  };

  const handleReset = () => {
    setResult(null);
    setError(null);
  };

  return (
    <div className="app">
      <div className="app-background">
        <div className="gradient-orb gradient-orb-1" />
        <div className="gradient-orb gradient-orb-2" />
        <div className="gradient-orb gradient-orb-3" />
      </div>
      <Header />
      <main className="main-content">
        <div className="container">
          <UploadSection
            engines={engines}
            selectedEngine={selectedEngine}
            onEngineChange={setSelectedEngine}
            onFileUpload={handleFileUpload}
            isLoading={isLoading}
            hasResult={!!result}
            onReset={handleReset}
          />
          {error && (
            <div className="error-message">
              <span className="error-icon">⚠</span>
              {error}
            </div>
          )}
          {result && <ResultsSection result={result} />}
        </div>
      </main>
    </div>
  );
}

export default App;

