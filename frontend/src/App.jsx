import { useState } from "react";
import { Box, Typography, IconButton } from "@mui/material";
import { Brightness4, Brightness7 } from "@mui/icons-material";
import UploadCard from "./components/UploadCard";
import ResultCard from "./components/ResultCard";
import { createTheme, ThemeProvider } from "@mui/material/styles";

function App() {

  const [report, setReport] = useState(null);
  const [darkMode, setDarkMode] = useState(false);

  const theme = createTheme({
    palette: {
      mode: darkMode ? "dark" : "light",
      primary: { main: "#4CAF50" }
    }
  });

  return (
    <ThemeProvider theme={theme}>

      {/* FULL SCREEN CENTER WRAPPER */}
      <Box
        sx={{
          height: "100vh",
          width: "100%",
          display: "flex",
          justifyContent: "center",
          alignItems: "center"
        }}
      >

        {/* CONTENT BOX */}
        <Box
          sx={{
            width: 450,
            display: "flex",
            flexDirection: "column",
            gap: 3
          }}
        >

          <Box display="flex" alignItems="center" gap={2}>
            <Typography variant="h4">
              AI ID Fraud Detection
            </Typography>

            <IconButton onClick={() => setDarkMode(!darkMode)}>
              {darkMode ? <Brightness7 /> : <Brightness4 />}
            </IconButton>
          </Box>

          <UploadCard setReport={setReport} />

          {report && <ResultCard report={report} />}

        </Box>

      </Box>

    </ThemeProvider>
  );
}

export default App;