import { LinearProgress, Typography } from "@mui/material";

function RiskBar({ score }) {

  return (
    <div style={{ marginTop: 10 }}>
      <Typography variant="body2">
        Fraud Risk Level
      </Typography>

      <LinearProgress
        variant="determinate"
        value={Math.min(score,100)}
        style={{
          height: 10,
          borderRadius: 5,
          marginTop: 5
        }}
      />
    </div>
  );
}

export default RiskBar;