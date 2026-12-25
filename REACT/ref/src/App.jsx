import React, { useEffect, useRef } from "react";

function App() {
  const counterRef = useRef(1);
  const focusRef = useRef(null);

  const increment = () => {
    counterRef.current = counterRef.current + 1;
    console.log(counterRef.current);
  };

  useEffect(() => {
    focusRef.current.focus();
  }, []);

  return (
    <div>
      <input type="text" ref={focusRef} placeholder="Enter Name" />
      <input type="text" placeholder="Enter Name" />
      <input type="text" placeholder="Enter Name" />

      <button onClick={increment}>Count</button>
      <button onClick={() => focusRef.current.focus()}>Focus</button>
    </div>
  );
}

export default App;
