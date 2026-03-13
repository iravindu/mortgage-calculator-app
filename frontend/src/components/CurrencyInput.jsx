import React from "react";

function formatNumber(value) {
  if (!value) return "";

  const number = value.replace(/,/g, "");
  return Number(number).toLocaleString();
}

function CurrencyInput({ value, onChange, placeholder }) {
  const handleChange = (e) => {
    const raw = e.target.value.replace(/,/g, "");

    if (!/^\d*$/.test(raw)) return;

    const formatted = formatNumber(raw);

    onChange(raw, formatted);
  };

  return (
    <input
      type="text"
      className="form-control uber-input"
      value={value}
      onChange={handleChange}
      placeholder={placeholder}
    />
  );
}

export default CurrencyInput;