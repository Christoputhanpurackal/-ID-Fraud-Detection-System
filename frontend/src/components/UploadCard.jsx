import { useState } from "react";
import axios from "axios";
import {
  Card,
  CardContent,
  Button,
  Typography,
  Box,
} from "@mui/material";

function UploadCard({ setReport }) {

  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {

    const selected = e.target.files[0];

    setFile(selected);

    if (selected) {
      setPreview(URL.createObjectURL(selected));
    }
  };

  const uploadFile = async () => {

    if (!file) {
      alert("Upload an image");
      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();
      formData.append("file", file);

      const response = await axios.post(
        "http://127.0.0.1:8000/fraud-check",
        formData
      );

      setReport(response.data.report);

    } catch (err) {

      console.error(err);
      alert("Error calling API");

    } finally {

      setLoading(false);

    }
  };

  return (
    <Card>
      <CardContent>

        <Typography variant="h6" align="center">
          Upload ID Document
        </Typography>

        <Box
          display="flex"
          flexDirection="column"
          alignItems="center"
          gap={2}
          mt={2}
        >

          <input type="file" accept="image/*" onChange={handleFileChange} />

          {preview && (
            <img
              src={preview}
              alt="preview"
              style={{
                width: 200,
                borderRadius: 10,
                border: "1px solid #ccc",
              }}
            />
          )}

          <Button
            variant="contained"
            onClick={uploadFile}
            disabled={loading}
          >
            {loading ? "Analyzing..." : "Analyze Document"}
          </Button>

        </Box>

      </CardContent>
    </Card>
  );
}

export default UploadCard;