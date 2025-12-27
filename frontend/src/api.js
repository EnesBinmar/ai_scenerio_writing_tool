import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const scenarioApi = {
  // Templates
  getTemplates: () => api.get('/templates'),
  getTemplate: (id) => api.get(`/templates/${id}`),

  // Scenarios
  createScenario: (data) => api.post('/scenarios/create', data),
  getScenario: (id) => api.get(`/scenarios/${id}`),
  listScenarios: () => api.get('/scenarios'),
  deleteScenario: (id) => api.delete(`/scenarios/${id}`),
  updateScript: (scenarioId, pageNumber, content) => 
    api.post(`/scenarios/${scenarioId}/update-script`, {
      scenario_id: scenarioId,
      page_number: pageNumber,
      content: content
    }),

  // AI Features
  analyze: (data) => api.post('/ai/analyze', data),
  quickSummary: (scenarioId, pageNumber) => 
    api.get(`/ai/quick-summary/${scenarioId}/${pageNumber}`),
};

export default api;
