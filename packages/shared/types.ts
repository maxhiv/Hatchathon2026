/**
 * Shared TypeScript types and interfaces
 */

export interface Video {
  id: string;
  title: string;
  duration: number;
  uploadedAt: Date;
  status: 'processing' | 'ready' | 'failed';
}

export interface Segment {
  id: string;
  videoId: string;
  startTime: number;
  endTime: number;
  transcription: string;
  confidence: number;
  score?: number;
}

export interface Clip {
  id: string;
  segmentId: string;
  videoId: string;
  title: string;
  description: string;
  thumbnailUrl: string;
  status: 'pending' | 'rendered' | 'published';
}

export interface FeedbackEvent {
  clipId: string;
  userId: string;
  feedback: 'thumbs_up' | 'thumbs_down';
  timestamp: Date;
}
