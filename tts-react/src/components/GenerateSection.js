import React from "react";

function GenerateSection({ onCreateOrder, loading }) {
  const handleGenerateClick = () => {
    onCreateOrder();
  };

  return (
    <section className="payment-section">
      <h2>语音生成</h2>

      <div className="pricing-info">
        <p>
          <span className="price"></span>
        </p>
        <p>
          <span className="current-cost"></span>
        </p>
      </div>

      <button
        className={`btn-primary ${loading ? "loading" : ""}`}
        onClick={handleGenerateClick}
        disabled={loading}
      >
        {loading ? "生成中..." : "生成语音"}
      </button>
    </section>
  );
}

export default GenerateSection;
