import React from 'react';
import { Box, Card, CardContent, Typography } from '@mui/material';
import ReactMarkdown from 'react-markdown';

interface SummaryPanelProps {
  summary: string | null;
  loading?: boolean;
}

const SummaryPanel: React.FC<SummaryPanelProps> = ({ summary, loading }) => {
  if (loading) {
    return <Typography>Generating summary...</Typography>;
  }

  if (!summary) {
    return <Typography>No summary available</Typography>;
  }

  return (
    <Card>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Summary
        </Typography>
        <Box sx={{ mt: 2 }}>
          <ReactMarkdown>{summary}</ReactMarkdown>
        </Box>
      </CardContent>
    </Card>
  );
};

export default SummaryPanel;
