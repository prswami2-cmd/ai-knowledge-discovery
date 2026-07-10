import React, { useState } from 'react';
import { Box, Button, CircularProgress, Alert } from '@mui/material';
import { useDropzone } from 'react-dropzone';
import { useDispatch } from 'react-redux';
import { setLoading, addDocument, setError } from '@store/slices/documentsSlice';
import apiClient from '@services/api';
import styles from './DocumentUpload.module.css';

const DocumentUpload: React.FC = () => {
  const dispatch = useDispatch();
  const [loading, setLoadingLocal] = useState(false);
  const [message, setMessage] = useState<{ type: 'success' | 'error'; text: string } | null>(null);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop: async (acceptedFiles) => {
      if (acceptedFiles.length === 0) return;

      setLoadingLocal(true);
      dispatch(setLoading(true));
      dispatch(setError(null));

      try {
        const response = await apiClient.uploadDocuments(acceptedFiles);
        const { documents } = response.data;

        // Add each document to store
        documents.forEach((doc: any) => {
          dispatch(addDocument(doc));
        });

        setMessage({ type: 'success', text: `Successfully uploaded ${documents.length} document(s)` });
      } catch (error: any) {
        const errorMsg = error.response?.data?.detail || 'Failed to upload documents';
        dispatch(setError(errorMsg));
        setMessage({ type: 'error', text: errorMsg });
      } finally {
        setLoadingLocal(false);
        dispatch(setLoading(false));
      }
    },
  });

  return (
    <Box className={styles.container}>
      <Box {...getRootProps()} className={`${styles.dropzone} ${isDragActive ? styles.active : ''}`}>
        <input {...getInputProps()} />
        {loading ? (
          <CircularProgress />
        ) : (
          <>
            <p>Drag & drop documents here, or click to select files</p>
            <p>Supported formats: PDF, DOCX, TXT, PPTX</p>
            <Button variant="contained" component="span">
              Select Files
            </Button>
          </>
        )}
      </Box>
      {message && <Alert severity={message.type}>{message.text}</Alert>}
    </Box>
  );
};

export default DocumentUpload;
