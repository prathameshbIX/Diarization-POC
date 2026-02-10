import type { DiarizationResponse } from '../types';
import './ResultsSection.css';

interface ResultsSectionProps {
  result: DiarizationResponse;
}

export function ResultsSection({ result }: ResultsSectionProps) {
  const { engine, filename, result: diarization } = result;
  const { speakers, segments, total_duration } = diarization;

  return (
    <section className="results-section">
      <div className="results-header">
        <div className="results-title">
          <h2>Diarization Results</h2>
          <div className="results-meta">
            <span className="meta-item">
              <span className="meta-label">File:</span>
              <span className="meta-value">{filename}</span>
            </span>
            <span className="meta-divider">•</span>
            <span className="meta-item">
              <span className="meta-label">Engine:</span>
              <span className="meta-value engine-badge">{engine}</span>
            </span>
            <span className="meta-divider">•</span>
            <span className="meta-item">
              <span className="meta-label">Duration:</span>
              <span className="meta-value">{formatDuration(total_duration)}</span>
            </span>
          </div>
        </div>
      </div>

      <div className="speakers-overview">
        <h3>Speakers Detected</h3>
        <div className="speakers-list">
          {speakers.map((speaker) => {
            const speakerSegments = segments.filter((s) => s.speaker_id === speaker.id);
            const speakerDuration = speakerSegments.reduce(
              (acc, s) => acc + (s.end_time - s.start_time),
              0
            );
            const percentage = (speakerDuration / total_duration) * 100;

            return (
              <div key={speaker.id} className="speaker-card">
                <div className="speaker-avatar" style={{ background: speaker.color }}>
                  {speaker.label.charAt(0)}
                </div>
                <div className="speaker-info">
                  <span className="speaker-name">{speaker.label}</span>
                  <span className="speaker-stats">
                    {speakerSegments.length} segments • {formatDuration(speakerDuration)}
                  </span>
                </div>
                <div className="speaker-percentage">
                  <div className="percentage-bar">
                    <div
                      className="percentage-fill"
                      style={{ width: `${percentage}%`, background: speaker.color }}
                    />
                  </div>
                  <span className="percentage-text">{percentage.toFixed(1)}%</span>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      <div className="timeline-section">
        <h3>Timeline</h3>
        <div className="timeline-bar">
          {segments.map((segment, index) => {
            const speaker = speakers.find((s) => s.id === segment.speaker_id);
            const left = (segment.start_time / total_duration) * 100;
            const width = ((segment.end_time - segment.start_time) / total_duration) * 100;

            return (
              <div
                key={index}
                className="timeline-segment"
                style={{
                  left: `${left}%`,
                  width: `${width}%`,
                  background: speaker?.color || '#666',
                }}
                title={`${segment.speaker_label}: ${formatDuration(segment.start_time)} - ${formatDuration(segment.end_time)}`}
              />
            );
          })}
        </div>
        <div className="timeline-labels">
          <span>0:00</span>
          <span>{formatDuration(total_duration / 2)}</span>
          <span>{formatDuration(total_duration)}</span>
        </div>
      </div>

      <div className="transcript-section">
        <h3>Transcript</h3>
        <div className="transcript-list">
          {segments.map((segment, index) => {
            const speaker = speakers.find((s) => s.id === segment.speaker_id);

            return (
              <div
                key={index}
                className="transcript-item"
                style={{ '--speaker-color': speaker?.color || '#666' } as React.CSSProperties}
              >
                <div className="transcript-time">
                  <span className="time-badge">{formatDuration(segment.start_time)}</span>
                </div>
                <div className="transcript-content">
                  <div className="transcript-speaker">
                    <span
                      className="speaker-dot"
                      style={{ background: speaker?.color || '#666' }}
                    />
                    <span className="speaker-label">{segment.speaker_label}</span>
                  </div>
                  <p className="transcript-text">{segment.text}</p>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}

function formatDuration(seconds: number): string {
  const mins = Math.floor(seconds / 60);
  const secs = Math.floor(seconds % 60);
  return `${mins}:${secs.toString().padStart(2, '0')}`;
}

