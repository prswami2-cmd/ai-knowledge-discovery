import React, { useState } from 'react';
import {
  Container,
  Box,
  Typography,
  TextField,
  Button,
  CircularProgress,
  Tabs,
  Tab,
} from '@mui/material';
import { useDispatch, useSelector } from 'react-redux';
import { RootState } from '@store/store';
import SearchInterface from '@components/SearchInterface/SearchInterface';
import ConflictViewer from '@components/ConflictViewer/ConflictViewer';
import SummaryPanel from '@components/SummaryPanel/SummaryPanel';
import RecommendationPanel from '@components/RecommendationPanel/RecommendationPanel';
import apiClient from '@services/api';

const Analysis: React.FC = () => {
  const dispatch = useDispatch();
  const { documents } = useSelector((state: RootState) => state.documents);
  const { conflicts, summary, recommendations, loading: analysisLoading } = useSelector(
    (state: RootState) => state.analysis
  );
  const [tabValue, setTabValue] = useState(0);
  const [selectedDocs, setSelectedDocs] = useState<string[]>([]);
  const [decisionContext, setDecisionContext] = useState('');

  const handleAnalyze = async (analysisType: 'conflicts' | 'summary' | 'recommendations') => {
    if (selectedDocs.length === 0) {
      alert('Please select at least one document');
      return;
    }

    try {
      if (analysisType === 'conflicts') {
        const response = await apiClient.detectConflicts(selectedDocs);
        // Handle response
      } else if (analysisType === 'summary') {
        const response = await apiClient.generateSummary(selectedDocs);
        // Handle response
      } else if (analysisType === 'recommendations' && decisionContext) {
        const response = await apiClient.getRecommendations(selectedDocs, decisionContext);
        // Handle response
      }
    } catch (error) {
      console.error('Analysis failed', error);
    }
  };

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h4" gutterBottom>
        Analysis
      </Typography>

      <Box sx={{ mb: 3 }}>
        <SearchInterface />
      </Box>

      <Box sx={{ borderBottom: 1, borderColor: 'divider', mb: 3 }}>
        <Tabs value={tabValue} onChange={(e, val) => setTabValue(val)}>
          <Tab label="Conflicts" />
          <Tab label="Summary" />
          <Tab label="Recommendations" />
        </Tabs>
      </Box>

      {tabValue === 0 && (
        <Box>
          <Button
            variant="contained"
            onClick={() => handleAnalyze('conflicts')}
            disabled={analysisLoading}
          >
            {analysisLoading ? <CircularProgress size={24} /> : 'Detect Conflicts'}
          </Button>
          <Box sx={{ mt: 2 }}>
            <ConflictViewer conflicts={conflicts} />
          </Box>
        </Box>
      )}

      {tabValue === 1 && (
        <Box>
          <Button
            variant="contained"
            onClick={() => handleAnalyze('summary')}
            disabled={analysisLoading}
          >
            {analysisLoading ? <CircularProgress size={24} /> : 'Generate Summary'}
          </Button>
          <Box sx={{ mt: 2 }}>
            <SummaryPanel summary={summary} loading={analysisLoading} />
          </Box>
        </Box>
      )}

      {tabValue === 2 && (
        <Box>
          <TextField
            fullWidth
            label="Decision Context"
            multiline
            rows={3}
            value={decisionContext}
            onChange={(e) => setDecisionContext(e.target.value)}
            sx={{ mb: 2 }}
          />
          <Button
            variant="contained"
            onClick={() => handleAnalyze('recommendations')}
            disabled={analysisLoading || !decisionContext}
          >
            {analysisLoading ? <CircularProgress size={24} /> : 'Get Recommendations'}
          </Button>
          <Box sx={{ mt: 2 }}>
            <RecommendationPanel recommendations={recommendations} loading={analysisLoading} />
          </Box>
        </Box>
      )}
    </Container>
  );
};

export default Analysis;
