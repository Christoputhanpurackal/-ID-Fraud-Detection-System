import { Card, CardContent, Typography, List, ListItem } from "@mui/material";
import RiskBar from "./RiskBar";

function ResultCard({ report }) {

  if (!report) return null;

  const statusColor =
    report.document_status === "SUSPICIOUS"
      ? "red"
      : "green";

  return (
    <Card
      sx={{
        width: "100%",
        borderRadius: 3,
        boxShadow: 6,
        marginTop: 3
      }}
    >
      <CardContent>

        <Typography variant="h6">
          Analysis Result
        </Typography>

        <Typography sx={{ color: statusColor, mt: 1 }}>
          Status: {report.document_status}
        </Typography>

        <Typography>
          Risk Score: {report.risk_score}
        </Typography>

        <RiskBar score={report.risk_score} />

        <Typography variant="subtitle1" sx={{ mt: 2 }}>
          Reasons
        </Typography>

        <List>
          {(report.reasons || []).map((r, i) => (
            <ListItem key={i}>{r}</ListItem>
          ))}
        </List>

      </CardContent>
    </Card>
  );
}

export default ResultCard;