import axios, { AxiosInstance } from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

class APIClient {
  private client: AxiosInstance;
  private token: string | null = null;

  constructor() {
    this.client = axios.create({
      baseURL: API_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add token to requests
    this.client.interceptors.request.use((config) => {
      if (this.token) {
        config.headers.Authorization = `Bearer ${this.token}`;
      }
      return config;
    });
  }

  setToken(token: string) {
    this.token = token;
  }

  clearToken() {
    this.token = null;
  }

  // Documents
  uploadDocuments(files: File[]) {
    const formData = new FormData();
    files.forEach((file) => formData.append('files', file));
    return this.client.post('/api/documents/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  }

  getDocuments(skip: number = 0, limit: number = 50) {
    return this.client.get('/api/documents', { params: { skip, limit } });
  }

  getDocument(documentId: string) {
    return this.client.get(`/api/documents/${documentId}`);
  }

  deleteDocument(documentId: string) {
    return this.client.delete(`/api/documents/${documentId}`);
  }

  // Search
  semanticSearch(query: string, topK: number = 10, filters: any = {}) {
    return this.client.post('/api/search', {
      query,
      top_k: topK,
      filters,
    });
  }

  advancedSearch(
    query: string,
    documentIds: string[] = [],
    entityTypes: string[] = [],
    tags: string[] = [],
    topK: number = 10
  ) {
    return this.client.post('/api/search/advanced', {
      query,
      document_ids: documentIds,
      entity_types: entityTypes,
      tags,
      top_k: topK,
    });
  }

  getCitations(documentId: string) {
    return this.client.get(`/api/search/citations/${documentId}`);
  }

  // Analysis
  detectConflicts(documentIds: string[], focusAreas: string[] = []) {
    return this.client.post('/api/analysis/conflicts', {
      document_ids: documentIds,
      focus_areas: focusAreas,
    });
  }

  generateSummary(documentIds: string[], summaryType: string = 'brief', maxLength: number = 500) {
    return this.client.post('/api/analysis/summary', {
      document_ids: documentIds,
      summary_type: summaryType,
      max_length: maxLength,
    });
  }

  getRecommendations(documentIds: string[], decisionContext: string, criteria: string[] = []) {
    return this.client.post('/api/analysis/recommendations', {
      document_ids: documentIds,
      decision_context: decisionContext,
      criteria,
    });
  }

  generateExecutiveSummary(documentIds: string[], focusAreas: string[] = []) {
    return this.client.post('/api/analysis/executive-summary', {
      document_ids: documentIds,
      focus_areas: focusAreas,
    });
  }

  // Insights
  getOverview() {
    return this.client.get('/api/insights/overview');
  }

  getEntities(entityType?: string) {
    return this.client.get('/api/insights/entities', { params: { entity_type: entityType } });
  }

  getRelationships() {
    return this.client.get('/api/insights/relationships');
  }

  // Health check
  healthCheck() {
    return this.client.get('/health');
  }
}

export const apiClient = new APIClient();
export default apiClient;
