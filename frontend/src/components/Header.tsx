import './Header.css';

export function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <div className="logo-icon">
            <div className="waveform-bars">
              {[...Array(7)].map((_, i) => (
                <span key={i} className="bar" style={{ animationDelay: `${i * 0.1}s` }} />
              ))}
            </div>
          </div>
          <div className="logo-text">
            <h1>Diarization</h1>
            <span className="logo-badge">POC</span>
          </div>
        </div>
        <p className="tagline">Speaker identification & segmentation experiments</p>
      </div>
    </header>
  );
}

