import type { DiarizationResponse, AvailableEnginesResponse } from '../types';

const API_BASE = '/api';

export async function getAvailableEngines(): Promise<AvailableEnginesResponse> {
  const response = await fetch(`${API_BASE}/engines`);
  if (!response.ok) {
    throw new Error('Failed to fetch available engines');
  }
  return response.json();
}

export async function diarizeAudio(
  file: File,
  engine: string
): Promise<DiarizationResponse> {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('engine', engine);

  const response = await fetch(`${API_BASE}/diarize`, {
    method: 'POST',
    body: formData,
  });

  if (!response.ok) {
    throw new Error('Failed to process audio file');
  }

  return response.json();
}

