const [error, setError] = useState("");

const handleCalculate = async () => {
  try {
    setError("");

    const payload = {
      loan_amount: Number(loanAmount.replace(/,/g, "")),
      down_payment: Number(downPayment.replace(/,/g, "")),
      loan_term_years: Number(loanTerm),
      annual_interest: Number(interest),
    };

    const res = await calculateMortgage(payload);

    const formatted = Number(res.data.monthly_payment).toLocaleString(
      undefined,
      { minimumFractionDigits: 2, maximumFractionDigits: 2 }
    );

    setMonthlyPayment(formatted);
  } catch (err) {
    setError("Unable to calculate mortgage right now.");
    console.error(err);
  }
};