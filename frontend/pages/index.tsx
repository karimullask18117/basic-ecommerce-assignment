import { useEffect, useState } from 'react'
import axios from 'axios'
import CheckoutForm from '../components/CheckoutForm'
import ProductCard from '../components/ProductCard'

export default function Home() {
  const [products, setProducts] = useState<any[]>([])

  useEffect(() => {
    axios.get('/api/products').then(r => setProducts(r.data))
  }, [])

  return (
    <main className='max-w-4xl mx-auto p-6'>
      <h1 className='text-3xl font-bold mb-6'>Basic Ecommerce</h1>
      <section className='grid grid-cols-3 gap-4'>
        {products.map(p => <ProductCard key={p.id} product={p} />)}
      </section>
      <section className='mt-8'>
        <CheckoutForm />
      </section>
    </main>
  )
}
