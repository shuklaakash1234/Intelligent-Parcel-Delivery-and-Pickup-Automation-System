import React from "react";
import { View, Text, Button } from "react-native";
import { useNavigation } from "@react-navigation/native";

export default function HomeScreen() {
  const navigation = useNavigation<any>();

  return (
    <View style={{ flex: 1, alignItems: "center", justifyContent: "center" }}>
      <Text style={{ fontSize: 24, fontWeight: "bold" }}>Driver App</Text>
      <Button title="Go to Routes" onPress={() => navigation.navigate("Route")} />
      <Button title="Go to Tracking" onPress={() => navigation.navigate("Tracking")} />
    </View>
  );
}
