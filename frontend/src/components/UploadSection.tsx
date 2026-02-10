import { useRef, useState, useCallback } from 'react';
import type { EngineInfo } from '../types';
import './UploadSection.css';

interface UploadSectionProps {
  engines: EngineInfo[];
  selectedEngine: string;
  onEngineChange: (engine: string) => void;
  onFileUpload: (file: File) => void;
  isLoading: boolean;
  hasResult: boolean;
  onReset: () => void;
}

export function UploadSection({
  engines,
  selectedEngine,
  onEngineChange,
  onFileUpload,
  isLoading,
  hasResult,
  onReset,
}: UploadSectionProps) {
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [isDragging, setIsDragging] = useState(false);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);

  const handleDragOver = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(true);
  }, []);

  const handleDragLeave = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(false);
  }, []);

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(false);
    const file = e.dataTransfer.files[0];
    if (file && file.type.startsWith('audio/')) {
      setSelectedFile(file);
    }
  }, []);

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      setSelectedFile(file);
    }
  };

  const handleProcess = () => {
    if (selectedFile) {
      onFileUpload(selectedFile);
    }
  };

  const handleClear = () => {
    setSelectedFile(null);
    onReset();
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const selectedEngineInfo = engines.find((e) => e.id === selectedEngine);

  return (
    <section className="upload-section">
      <div className="section-header">
        <h2>Upload Audio</h2>
        <p>Select a diarization engine and upload an audio file to analyze</p>
      </div>

      <div className="engine-selector">
        <label className="selector-label">Diarization Engine</label>
        <div className="engine-options">
          {engines.map((engine) => (
            <button
              key={engine.id}
              className={`engine-option ${selectedEngine === engine.id ? 'active' : ''}`}
              onClick={() => onEngineChange(engine.id)}
              disabled={isLoading}
            >
              <span className="engine-name">{engine.name}</span>
              <span className="engine-desc">{engine.description}</span>
            </button>
          ))}
        </div>
        {selectedEngineInfo && (
          <div className="selected-engine-info">
            <span className="info-label">Selected:</span>
            <span className="info-value">{selectedEngineInfo.name}</span>
          </div>
        )}
      </div>

      <div
        className={`dropzone ${isDragging ? 'dragging' : ''} ${selectedFile ? 'has-file' : ''}`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        onClick={() => !selectedFile && fileInputRef.current?.click()}
      >
        <input
          ref={fileInputRef}
          type="file"
          accept="audio/*"
          onChange={handleFileSelect}
          className="file-input"
        />
        {selectedFile ? (
          <div className="file-preview">
            <div className="file-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M9 18V5l12-2v13" />
                <circle cx="6" cy="18" r="3" />
                <circle cx="18" cy="16" r="3" />
              </svg>
            </div>
            <div className="file-details">
              <span className="file-name">{selectedFile.name}</span>
              <span className="file-size">{formatFileSize(selectedFile.size)}</span>
            </div>
          </div>
        ) : (
          <div className="dropzone-content">
            <div className="upload-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
                <polyline points="17 8 12 3 7 8" />
                <line x1="12" y1="3" x2="12" y2="15" />
              </svg>
            </div>
            <p className="dropzone-text">
              <span className="highlight">Click to upload</span> or drag and drop
            </p>
            <p className="dropzone-hint">MP3, WAV, M4A, or other audio formats</p>
          </div>
        )}
      </div>

      <div className="action-buttons">
        {selectedFile && (
          <button className="btn btn-secondary" onClick={handleClear} disabled={isLoading}>
            Clear
          </button>
        )}
        <button
          className="btn btn-primary"
          onClick={handleProcess}
          disabled={!selectedFile || isLoading}
        >
          {isLoading ? (
            <>
              <span className="spinner" />
              Processing...
            </>
          ) : hasResult ? (
            'Process Again'
          ) : (
            'Process Audio'
          )}
        </button>
      </div>
    </section>
  );
}

function formatFileSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

