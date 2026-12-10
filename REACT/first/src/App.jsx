import React from "react";
import StudentCard from "./Component/StudentCart";

const studnetData = [
  {
    id: 1,
    name: "rakesh",
    col: "sies",
    roll: 24,
    city: "mumbai",
  },
  {
    id: 2,
    name: "rah",
    col: "sie",
    roll: 4,
    city: "mubi",
  },
  {
    id: 3,
    name: "rake",
    col: "ses",
    roll: 2,
    city: "mbai",
  },
  {
    id: 4,
    name: "rash",
    col: "sis",
    roll: 24,
    city: "mmbai",
  },
];

function App() {
  return (
    <div>
      {studnetData.map((item, idx) => (
        <StudentCard
          key={item.id}
          mame={item.name}
          rol={item.roll}
          col={item.col}
          cit={item.city}
        />
      ))}
    </div>
  );
}

export default App;
