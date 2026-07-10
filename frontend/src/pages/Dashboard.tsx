import React, { useEffect, useState } from 'react';
import { Container, Grid, Box, Typography, Card, CardContent } from '@mui/material';
import { useSelector } from 'react-redux';
import { RootState } from '@store/store';
import apiClient from '@services/api';

const Dashboard: React.FC = () => {
  const documents = useSelector((state: RootState) => state.documents.documents);
  const [overview, setOverview] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchOverview = async () => {
      try {
        const response = await apiClient.getOverview();
        setOverview(response.data.overview);
      } catch (error) {
        console.error('Failed to fetch overview', error);
      } finally {
        setLoading(false);
      }
    };

    fetchOverview();
  }, [documents]);

  if (loading) {
    return <Typography>Loading...</Typography>;
  }

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h4" gutterBottom>
        Dashboard
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Total Documents
              </Typography>
              <Typography variant="h5">{overview?.total_documents || 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Total Chunks
              </Typography>
              <Typography variant="h5">{overview?.total_chunks || 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Total Size
              </Typography>
              <Typography variant="h5">{overview?.total_size_mb || 0} MB</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography color="textSecondary" gutterBottom>
                Processing Status
              </Typography>
              <Typography variant="body2">
                ✓ Completed: {overview?.processing_status?.completed || 0}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Container>
  );
};

export default Dashboard;
