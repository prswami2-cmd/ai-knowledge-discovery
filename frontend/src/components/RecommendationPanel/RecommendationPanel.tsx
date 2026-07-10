import React from 'react';
import { Box, Card, CardContent, Typography } from '@mui/material';
import ReactMarkdown from 'react-markdown';

interface RecommendationPanelProps {
  recommendations: any | null;
  loading?: boolean;
}

const RecommendationPanel: React.FC<RecommendationPanelProps> = ({ recommendations, loading }) => {
  if (loading) {
    return <Typography>Generating recommendations...</Typography>;
  }

  if (!recommendations) {
    return <Typography>No recommendations available</Typography>;
  }

  return (
    <Card>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Recommendations
        </Typography>
        <Box sx={{ mt: 2 }}>
          <ReactMarkdown>{recommendations.recommendations}</ReactMarkdown>
        </Box>
      </CardContent>
    </Card>
  );
};

export default RecommendationPanel;
