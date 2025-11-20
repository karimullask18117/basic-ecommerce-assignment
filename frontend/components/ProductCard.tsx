import React from 'react'

export default function ProductCard({product}:{product:any}) {
  return (
    <div className='bg-white p-4 rounded shadow'>
      <img src={product.image||'/placeholder.png'} alt={product.name} className='h-32 w-full object-cover rounded' />
      <h3 className='mt-2 font-semibold'>{product.name}</h3>
      <p className='text-sm text-gray-600'>{product.description}</p>
      <div className='mt-2 flex justify-between items-center'>
        <span className='font-bold'>${product.price}</span>
        <span className='text-xs text-gray-500'>SKU: {product.sku}</span>
      </div>
    </div>
  )
}
