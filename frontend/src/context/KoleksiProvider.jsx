import { useCallback, useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

const API = import.meta.env.VITE_API_URL ?? 'http://localhost:8000'

async function panggil(path, opsi) {
  const res = await fetch(`${API}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...opsi,
  })
  if (!res.ok) throw new Error(`Permintaan gagal (status ${res.status})`)
  return res.status === 204 ? null : res.json()
}

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const muat = useCallback(async () => {
    try {
      setItems(await panggil('/items'))
      setError(null)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    muat()
  }, [muat])

  const tambah = async (item) => {
    const baru = await panggil('/items', { method: 'POST', body: JSON.stringify(item) })
    setItems((lama) => [...lama, baru])
  }

  const hapus = async (id) => {
    await panggil(`/items/${id}`, { method: 'DELETE' })
    setItems((lama) => lama.filter((item) => item.id !== id))
  }

  return (
    <KoleksiContext.Provider value={{ items, loading, error, tambah, hapus }}>
      {children}
    </KoleksiContext.Provider>
  )
}
