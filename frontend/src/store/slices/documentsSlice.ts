import { createSlice, PayloadAction } from '@reduxjs/toolkit';

interface Document {
  id: string;
  filename: string;
  file_type: string;
  file_size: number;
  status: string;
  created_at: string;
  chunks_count?: number;
}

interface DocumentsState {
  documents: Document[];
  loading: boolean;
  error: string | null;
  selectedDocumentId: string | null;
}

const initialState: DocumentsState = {
  documents: [],
  loading: false,
  error: null,
  selectedDocumentId: null,
};

const documentsSlice = createSlice({
  name: 'documents',
  initialState,
  reducers: {
    setLoading: (state, action: PayloadAction<boolean>) => {
      state.loading = action.payload;
    },
    setDocuments: (state, action: PayloadAction<Document[]>) => {
      state.documents = action.payload;
    },
    addDocument: (state, action: PayloadAction<Document>) => {
      state.documents.unshift(action.payload);
    },
    removeDocument: (state, action: PayloadAction<string>) => {
      state.documents = state.documents.filter((doc) => doc.id !== action.payload);
    },
    setSelectedDocument: (state, action: PayloadAction<string | null>) => {
      state.selectedDocumentId = action.payload;
    },
    setError: (state, action: PayloadAction<string | null>) => {
      state.error = action.payload;
    },
  },
});

export const { setLoading, setDocuments, addDocument, removeDocument, setSelectedDocument, setError } =
  documentsSlice.actions;
export default documentsSlice.reducer;
