import AssignmentIcon from '@mui/icons-material/Assignment';
import { Box, Container, Stack, Typography } from '@mui/material';

function App() {
  return (
    <Box sx={{ minHeight: '100vh', bgcolor: 'background.default' }}>
      <Container maxWidth="md" sx={{ py: 4 }}>
        <Stack spacing={3}>
          <Stack direction="row" spacing={1} sx={{ alignItems: 'center' }}>
            <AssignmentIcon color="primary" fontSize="large" />
            <Typography variant="h4" component="h1" color="primary">
              Ice Task Manager
            </Typography>
          </Stack>
          <Typography variant="body1" color="text.secondary">
            Gestor de tareas con priorización ICE
          </Typography>
        </Stack>
      </Container>
    </Box>
  );
}

export default App;
