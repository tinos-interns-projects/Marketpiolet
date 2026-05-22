import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer
} from "recharts";

import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {

  const [formData, setFormData] = useState({
    Channel: "facebook",
    Spend: "",
    Campaign_Duration: ""
  });

  const [prediction, setPrediction] = useState("");

  const [chartData, setChartData] = useState([]);

  // =========================================
  // HANDLE INPUT CHANGE
  // =========================================

  const handleChange = (e) => {

    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });

  };

  // =========================================
  // HANDLE SUBMIT
  // =========================================

  const handleSubmit = async (e) => {

    e.preventDefault();

    try {

      const response = await axios.post(
        "http://127.0.0.1:8000/api/predict/",
        {
          Channel: formData.Channel,
          Spend: Number(formData.Spend),
          Campaign_Duration: Number(formData.Campaign_Duration)
        }
      );

      const predictedValue = Number(
        response.data.prediction
      );

      // Prediction Text
      setPrediction(
        `Expected Conversions: ${predictedValue}`
      );

      // Graph Data
      setChartData([
        {
          conversions: predictedValue * 0.2,
          duration: 5
        },
        {
          conversions: predictedValue * 0.4,
          duration: 10
        },
        {
          conversions: predictedValue * 0.6,
          duration: 15
        },
        {
          conversions: predictedValue * 0.8,
          duration: 20
        },
        {
          conversions: predictedValue,
          duration: Number(formData.Campaign_Duration)
        }
      ]);

    } catch (error) {

      console.log(error);

      setPrediction(
        "Backend connection error"
      );

    }
  };

  // =========================================
  // UI
  // =========================================

  return (

    <div className="main-container">

      {/* LEFT SIDE */}

      <div className="left-side">

        <div className="card">

          <h1>
            Marketing Campaign Predictor
          </h1>

          <p className="subtitle">
            Predict customer conversions using AI
          </p>

          <form onSubmit={handleSubmit}>

            {/* CHANNEL */}

            <label>
              Marketing Channel
            </label>

            <select
              name="Channel"
              value={formData.Channel}
              onChange={handleChange}
            >

              <option value="facebook">
                Facebook
              </option>

              <option value="instagram">
                Instagram
              </option>

              <option value="tiktok">
                TikTok
              </option>

              <option value="email">
                Email
              </option>

              <option value="google ads">
                Google Ads
              </option>

            </select>

            {/* SPEND */}

            <label>
              Campaign Spend
            </label>

            <input
              type="number"
              name="Spend"
              placeholder="Enter campaign spend"
              value={formData.Spend}
              onChange={handleChange}
              required
            />

            {/* DURATION */}

            <label>
              Campaign Duration
            </label>

            <input
              type="number"
              name="Campaign_Duration"
              placeholder="Enter duration"
              value={formData.Campaign_Duration}
              onChange={handleChange}
              required
            />

            {/* BUTTON */}

            <button type="submit">
              Predict Conversions
            </button>

          </form>

          {/* RESULT */}

          {
            prediction && (
              <div className="result">
                {prediction}
              </div>
            )
          }

        </div>

      </div>

      {/* RIGHT SIDE */}

      <div className="right-side">

        <div className="chart-box">

          <h2>
            Conversion Analysis
          </h2>

          <ResponsiveContainer
            width="100%"
            height={500}
          >

            <LineChart data={chartData}>

              <CartesianGrid
                strokeDasharray="3 3"
              />

              <XAxis
                dataKey="conversions"
                label={{
                  value: "Expected Conversions",
                  position: "insideBottom",
                  offset: -5
                }}
              />

              <YAxis
                dataKey="duration"
                label={{
                  value: "Campaign Duration",
                  angle: -90,
                  position: "insideLeft"
                }}
              />

              <Tooltip />

              <Line
                type="monotone"
                dataKey="duration"
                stroke="#2563eb"
                strokeWidth={4}
                dot={{ r: 6 }}
                activeDot={{ r: 8 }}
              />

            </LineChart>

          </ResponsiveContainer>

        </div>

      </div>

    </div>

  );
}

export default App;