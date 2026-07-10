import { configureStore } from '@reduxjs/toolkit';
import documentsReducer from './slices/documentsSlice';
import searchReducer from './slices/searchSlice';
import analysisReducer from './slices/analysisSlice';

export const store = configureStore({
  reducer: {
    documents: documentsReducer,
    search: searchReducer,
    analysis: analysisReducer,
  },
});

export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;
