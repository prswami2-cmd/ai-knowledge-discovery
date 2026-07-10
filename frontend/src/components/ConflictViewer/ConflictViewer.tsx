import React from 'react';
import { Box, Card, CardContent, Typography, Chip, Stack } from '@mui/material';

interface ConflictViewerProps {
  conflicts: any[];
}

const ConflictViewer: React.FC<ConflictViewerProps> = ({ conflicts }) => {
  if (conflicts.length === 0) {
    return <Typography>No conflicts detected</Typography>;
  }

  return (
    <Box>
      {conflicts.map((conflict, index) => (
        <Card key={index} sx={{ mb: 2 }}>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              Conflict {index + 1}
            </Typography>
            <Typography variant="body2" paragraph>
              {conflict.conflict}
            </Typography>
            <Stack direction="row" spacing={1}>
              {conflict.documents_involved?.map((doc: string) => (
                <Chip key={doc} label={doc} variant="outlined" />
              ))}
            </Stack>
            <Chip
              label={`Confidence: ${conflict.confidence}`}
              color="primary"
              sx={{ mt: 1 }}
            />
          </CardContent>
        </Card>
      ))}
    </Box>
  );
};

export default ConflictViewer;
