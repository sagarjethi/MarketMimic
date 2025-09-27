import { useEffect, useState } from "react";
import { QueryCommand } from "@aws-sdk/lib-dynamodb";
import { ddb } from "../aws/dynamoClient";

const TABLE_NAME = "TradeOffData";

// Optional flag `enabled` to control when polling begins
export function useGameData(enabled = true) {
  const [candles, setCandles] = useState([]);
  const [news, setNews] = useState([]);

  useEffect(() => {
    let interval;

    if (!enabled) {
      // When disabled, clear any data to ensure UI shows demo/placeholder
      setCandles([]);
      setNews([]);
      return; // Don't start polling
    }

    async function fetchUpdates() {
      try {
        console.log('Fetching updates from DynamoDB...');
        
        // Check if AWS credentials are available
        const hasCredentials = import.meta.env.VITE_AWS_ACCESS_KEY_ID && import.meta.env.VITE_AWS_SECRET_ACCESS_KEY;
        
        if (!hasCredentials) {
          console.log('No AWS credentials found, skipping DynamoDB fetch');
          return;
        }
        
        // Fetch latest candles
        const candleRes = await ddb.send(
          new QueryCommand({
            TableName: TABLE_NAME,
            KeyConditionExpression: "EntityType = :etype",
            ExpressionAttributeValues: { ":etype": "OHLCV" },
            ScanIndexForward: false, // newest first
            Limit: 20,
          })
        );

        // Fetch latest news
        const newsRes = await ddb.send(
          new QueryCommand({
            TableName: TABLE_NAME,
            KeyConditionExpression: "EntityType = :etype",
            ExpressionAttributeValues: { ":etype": "News" },
            ScanIndexForward: false,
            Limit: 10,
          })
        );

        console.log('DynamoDB response - candles:', candleRes.Items?.length || 0, 'news:', newsRes.Items?.length || 0);
        
        if (candleRes.Items) {
          console.log('Sample candle from DynamoDB:', candleRes.Items[0]);
          setCandles(candleRes.Items.reverse());
        }
        if (newsRes.Items) setNews(newsRes.Items);
      } catch (err) {
        console.error("Error fetching updates:", err);
        console.error("Error details:", err.message);
        // Don't throw error, just log it and continue
      }
    }

    // Poll every 333ms
    interval = setInterval(fetchUpdates, 333);

    return () => clearInterval(interval);
  }, [enabled]);

  return { candles, news };
}
