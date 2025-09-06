import React, { useState } from "react";
import { View, TextInput, Button, Alert } from "react-native";
import AsyncStorage from "@react-native-async-storage/async-storage";
import api from "../api";

export default function LoginScreen({ navigation }: any) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const login = async () => {
    try {
      const res = await api.post("/auth/token/", { username, password });
      await AsyncStorage.setItem("token", res.data.access);
      navigation.replace("Home");
    } catch (error) {
      Alert.alert("Login failed", "Check your credentials");
    }
  };

  return (
    <View className="p-4">
      <TextInput className="bg-red border-2" placeholder="Username" value={username} onChangeText={setUsername} />
      <TextInput
        placeholder="Password"
        secureTextEntry
        value={password}
        onChangeText={setPassword}
      />
      <Button title="Login" onPress={login} />
    </View>
  );
}
