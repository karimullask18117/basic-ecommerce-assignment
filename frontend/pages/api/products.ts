// Simple proxy to backend running at :8000. In deployment change this to backend URL.
import axios from 'axios'
import type { NextApiRequest, NextApiResponse } from 'next'

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  try {
    const resp = await axios.get(process.env.BACKEND_URL || 'http://localhost:8000/products')
    res.status(200).json(resp.data)
  } catch (e:any) {
    res.status(500).json({error: e.message})
  }
}
