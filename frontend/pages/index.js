import { useState } from 'react'

export default function Home() {
  const [form, setForm] = useState({})
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value })
  }

  const submit = async (e) => {
    e.preventDefault()
    setLoading(true)
    try {
      const res = await fetch(`${apiUrl}/predict`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ features: form }),
      })
      const data = await res.json()
      setResult(data.price)
    } catch (err) {
      setResult('Error: ' + err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <main style={{ maxWidth: 900, margin: '0 auto', padding: 24, fontFamily: 'Inter, Arial' }}>
      <h1>Navi Mumbai House Price Predictor</h1>
      <p>Enter features below (use numeric values for numeric fields).</p>

      <form onSubmit={submit} style={{ display: 'grid', gap: 12 }}>
        <label>
          Area (sqft)
          <input name="area" onChange={handleChange} />
        </label>
        <label>
          Bedrooms
          <input name="bedrooms" onChange={handleChange} />
        </label>
        <label>
          Locality
          <input name="locality" onChange={handleChange} />
        </label>

        <button type="submit" disabled={loading}>
          {loading ? 'Predicting…' : 'Predict Price'}
        </button>
      </form>

      {result !== null && (
        <section style={{ marginTop: 24 }}>
          <h2>Predicted price</h2>
          <div style={{ fontSize: 20, fontWeight: 600 }}>{result}</div>
        </section>
      )}
    </main>
  )
}
