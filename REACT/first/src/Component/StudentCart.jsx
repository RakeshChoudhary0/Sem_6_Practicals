import React from "react";

const StudentCard = ({ name, rol, col, cit }) => {
  return (
    <div
      style={{
        border: "2px solid black",
      }}
    >
      <h2>{name}</h2>
      <h2>{rol}</h2>
      <h2>{col}</h2>
      <h2>{cit}</h2>
    </div>
  );
};

export default StudentCard;
