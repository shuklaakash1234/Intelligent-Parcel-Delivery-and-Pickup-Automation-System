import React, { useEffect, useState } from "react";
import { View, Text } from "react-native";

export default function TrackingScreen() {
  const [messages, setMessages] = useState<any[]>([]);

  useEffect(() => {
    const ws = new WebSocket("ws://127.0.0.1:8000/tracking/ws");

    ws.onmessage = (event) => {
      const msg = JSON.parse(event.data);
      setMessages((prev) => [...prev, msg]);
    };

    ws.onerror = (err) => {
      console.log("WebSocket error:", err);
    };

    return () => ws.close();
  }, []);

  return (
    <View style={{ flex: 1, padding: 20 }}>
      <Text style={{ fontSize: 20, marginBottom: 10 }}>Live Tracking</Text>
      {messages.map((m, i) => (
        <Text key={i}>
          {m.parcel_id}: {m.event} at {m.location.lat},{m.location.lng}
        </Text>
      ))}
    </View>
  );
}
