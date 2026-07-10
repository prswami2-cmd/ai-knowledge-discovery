import React, { useState } from 'react';
import {
  Box,
  TextField,
  Button,
  CircularProgress,
  Paper,
  Card,
  CardContent,
  Typography,
} from '@mui/material';
import { useDispatch, useSelector } from 'react-redux';
import { setQuery, setResults, setLoading, setError } from '@store/slices/searchSlice';
import { RootState } from '@store/store';
import apiClient from '@services/api';

const SearchInterface: React.FC = () => {
  const dispatch = useDispatch();
  const { query, loading, results } = useSelector((state: RootState) => state.search);
  const [localQuery, setLocalQuery] = useState(query);

  const handleSearch = async () => {
    if (!localQuery.trim()) return;

    dispatch(setQuery(localQuery));
    dispatch(setLoading(true));
    dispatch(setError(null));

    try {
      const response = await apiClient.semanticSearch(localQuery, 10);
      dispatch(setResults(response.data.results || []));
    } catch (error: any) {
      const errorMsg = error.response?.data?.detail || 'Search failed';
      dispatch(setError(errorMsg));
    } finally {
      dispatch(setLoading(false));
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      handleSearch();
    }
  };

  return (
    <Box sx={{ p: 2 }}>
      <Box sx={{ mb: 3, display: 'flex', gap: 2 }}>
        <TextField
          fullWidth
          placeholder="Search across documents..."
          value={localQuery}
          onChange={(e) => setLocalQuery(e.target.value)}
          onKeyPress={handleKeyPress}
          disabled={loading}
        />
        <Button variant="contained" onClick={handleSearch} disabled={loading}>
          {loading ? <CircularProgress size={24} /> : 'Search'}
        </Button>
      </Box>

      {results.length > 0 && (
        <Box>
          <Typography variant="h6" sx={{ mb: 2 }}>
            Results ({results.length})
          </Typography>
          {results.map((result, index) => (
            <Card key={index} sx={{ mb: 2 }}>
              <CardContent>
                <Typography color="textSecondary" gutterBottom>
                  {result.document_name} • Score: {result.similarity_score}
                </Typography>
                <Typography variant="body2">{result.content}</Typography>
              </CardContent>
            </Card>
          ))}
        </Box>
      )}
    </Box>
  );
};

export default SearchInterface;
