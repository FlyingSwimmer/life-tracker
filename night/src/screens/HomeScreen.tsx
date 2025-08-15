import React, { useState, useEffect } from "react";
import { View, TextInput, Button, Text } from "react-native";
import api from "../api";

export default function HomeScreen() {
  const [sleep, setSleep] = useState("");
  const [work, setWork] = useState("");
  const [workout, setWorkout] = useState("");
  const [cigarettes, setCigarettes] = useState("");
  const [stats, setStats] = useState<any>(null);

  const saveMetrics = async () => {
    await api.post("/metrics/", {
      sleep_hours: parseFloat(sleep),
      work_hours: parseFloat(work),
      workout_hours: parseFloat(workout),
      cigarettes: parseInt(cigarettes, 10),
    });
    fetchStats();
  };

  const fetchStats = async () => {
    const res = await api.get("/metrics/stats/");
    setStats(res.data);
  };

  useEffect(() => {
    fetchStats();
  }, []);

  return (
    <View style={{ padding: 20 }}>
      <TextInput placeholder="Sleep hours" onChangeText={setSleep} value={sleep} />
      <TextInput placeholder="Work hours" onChangeText={setWork} value={work} />
      <TextInput placeholder="Workout hours" onChangeText={setWorkout} value={workout} />
      <TextInput placeholder="Cigarettes" onChangeText={setCigarettes} value={cigarettes} />
      <Button title="Save" onPress={saveMetrics} />
      
      {stats && (
        <View style={{ marginTop: 20 }}>
          <Text>Weekly Average Cigarettes: {stats.cigarettes.avg}</Text>
          <Text>Min: {stats.cigarettes.min}  Max: {stats.cigarettes.max}</Text>
        </View>
      )}
    </View>
  );
}
