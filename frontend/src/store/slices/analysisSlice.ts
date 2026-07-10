import { createSlice, PayloadAction } from '@reduxjs/toolkit';

interface AnalysisState {
  conflicts: any[];
  summary: string | null;
  recommendations: any | null;
  executiveSummary: any | null;
  loading: boolean;
  error: string | null;
  analysisType: string | null;
}

const initialState: AnalysisState = {
  conflicts: [],
  summary: null,
  recommendations: null,
  executiveSummary: null,
  loading: false,
  error: null,
  analysisType: null,
};

const analysisSlice = createSlice({
  name: 'analysis',
  initialState,
  reducers: {
    setConflicts: (state, action: PayloadAction<any[]>) => {
      state.conflicts = action.payload;
      state.analysisType = 'conflict';
    },
    setSummary: (state, action: PayloadAction<string>) => {
      state.summary = action.payload;
      state.analysisType = 'summary';
    },
    setRecommendations: (state, action: PayloadAction<any>) => {
      state.recommendations = action.payload;
      state.analysisType = 'recommendations';
    },
    setExecutiveSummary: (state, action: PayloadAction<any>) => {
      state.executiveSummary = action.payload;
      state.analysisType = 'executive_summary';
    },
    setLoading: (state, action: PayloadAction<boolean>) => {
      state.loading = action.payload;
    },
    setError: (state, action: PayloadAction<string | null>) => {
      state.error = action.payload;
    },
    clearAnalysis: (state) => {
      state.conflicts = [];
      state.summary = null;
      state.recommendations = null;
      state.executiveSummary = null;
      state.analysisType = null;
      state.error = null;
    },
  },
});

export const {
  setConflicts,
  setSummary,
  setRecommendations,
  setExecutiveSummary,
  setLoading,
  setError,
  clearAnalysis,
} = analysisSlice.actions;
export default analysisSlice.reducer;
