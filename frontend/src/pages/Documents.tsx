import React, { useEffect } from 'react';
import { Container, Box, Typography, Button, Grid } from '@mui/material';
import { useDispatch, useSelector } from 'react-redux';
import { RootState } from '@store/store';
import { setDocuments, setLoading } from '@store/slices/documentsSlice';
import DocumentUpload from '@components/DocumentUpload/DocumentUpload';
import apiClient from '@services/api';

const Documents: React.FC = () => {
  const dispatch = useDispatch();
  const { documents, loading } = useSelector((state: RootState) => state.documents);

  useEffect(() => {
    fetchDocuments();
  }, []);

  const fetchDocuments = async () => {
    dispatch(setLoading(true));
    try {
      const response = await apiClient.getDocuments();
      dispatch(setDocuments(response.data.documents || []));
    } catch (error) {
      console.error('Failed to fetch documents', error);
    } finally {
      dispatch(setLoading(false));
    }
  };

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h4" gutterBottom>
        Documents
      </Typography>

      <Box sx={{ mb: 4 }}>
        <DocumentUpload />
      </Box>

      <Typography variant="h6" gutterBottom>
        Uploaded Documents ({documents.length})
      </Typography>

      <Grid container spacing={2}>
        {documents.map((doc) => (
          <Grid item xs={12} key={doc.id}>
            <Box
              sx={{
                p: 2,
                border: '1px solid #ddd',
                borderRadius: 1,
                display: 'flex',
                justifyContent: 'space-between',
                alignItems: 'center',
              }}
            >
              <Box>
                <Typography variant="subtitle1">{doc.filename}</Typography>
                <Typography variant="body2" color="textSecondary">
                  {doc.file_type.toUpperCase()} • {(doc.file_size / 1024).toFixed(2)} KB • {doc.chunks_count || 0} chunks
                </Typography>
              </Box>
              <Box>
                <Button size="small" color="error">
                  Delete
                </Button>
              </Box>
            </Box>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
};

export default Documents;
