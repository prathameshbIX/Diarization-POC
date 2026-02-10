export interface Speaker {
  id: string;
  label: string;
  color: string;
}

export interface Segment {
  speaker_id: string;
  speaker_label: string;
  start_time: number;
  end_time: number;
  text: string;
}

export interface DiarizationResult {
  speakers: Speaker[];
  segments: Segment[];
  total_duration: number;
}

export interface DiarizationResponse {
  success: boolean;
  engine: string;
  filename: string;
  result: DiarizationResult;
}

export interface EngineInfo {
  id: string;
  name: string;
  description: string;
  available: boolean;
}

export interface AvailableEnginesResponse {
  engines: EngineInfo[];
}

