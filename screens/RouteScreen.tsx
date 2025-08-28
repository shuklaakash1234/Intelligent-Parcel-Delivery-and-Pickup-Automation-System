import React, { useState } from "react";
import { View, Text, Button } from "react-native";
import { pushTracking } from "../api/tracking";
import { getCurrentLocation } from "../utils/location";

export default function RouteScreen() {
  const [status, setStatus] = useState("");

  const handleDelivered = async () => {
    try {
      const location = await getCurrentLocation();
      const res = await pushTracking("PRC-DRIVER-001", "delivered", location);
      setStatus("Delivered! " + JSON.stringify(res));
    } catch (err: any) {
      setStatus("Error: " + err.message);
    }
  };

  return (
    <View style={{ flex: 1, padding: 20 }}>
      <Text style={{ fontSize: 20 }}>Driver Route</Text>
      <Button title="Mark Delivered" onPress={handleDelivered} />
      <Text>{status}</Text>
    </View>
  );
}
