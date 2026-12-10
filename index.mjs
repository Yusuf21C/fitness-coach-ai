export function coach(profile, logs) {
  const {goal, equipment, days} = profile;
  if (!["strength","consistency"].includes(goal) || !["bodyweight","dumbbells"].includes(equipment)
      || !Number.isInteger(days) || days < 1 || days > 4) throw new Error("Invalid profile");
  if (logs.some(log => !Number.isInteger(log.effort) || log.effort < 1 || log.effort > 10 ||
       typeof log.completed !== "boolean" || typeof log.discomfort !== "boolean")) throw new Error("Invalid workout log");
  const recent = logs.slice(-4);
  const pause = recent.some(log => log.discomfort);
  if (pause) return {sessions: [], reason: "Recent discomfort flagged. Pause the automatic plan."};
  const recover = recent.some(log => log.effort >= 9);
  const lowAdherence = recent.filter(log => !log.completed).length >= 2;
  const movements = equipment === "dumbbells"
    ? ["Goblet squat", "Dumbbell row", "Dumbbell floor press"]
    : ["Chair squat", "Wall push-up", "Glute bridge"];
  const count = recover || lowAdherence ? Math.max(1,days-1) : days;
  const sets = goal === "strength" && !recover && !lowAdherence ? 3 : 2;
  return {sessions: Array.from({length:count}, (_,i) => ({day:i*2+1, movements, sets})),
    reason: recover ? "High recent effort" : lowAdherence ? "Recent sessions missed" : "Requested goal and availability"};
}
