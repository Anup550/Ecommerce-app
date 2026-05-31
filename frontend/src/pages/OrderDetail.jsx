import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import { orderAPI } from '../api/client'

export default function OrderDetail() {
  const { id } = useParams()
  const [order, setOrder] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadOrder()
  }, [id])

  const loadOrder = async () => {
    try {
      setLoading(true)
      const response = await orderAPI.getOrder(id)
      setOrder(response.data)
    } catch (err) {
      alert('Failed to load order')
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p className="text-lg text-gray-600">Loading...</p>
      </div>
    )
  }

  if (!order) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p className="text-lg text-red-600">Order not found</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-4xl mx-auto px-4">
        <div className="bg-white rounded-lg shadow p-8">
          <h1 className="text-3xl font-bold mb-6">Order Confirmation</h1>

          {/* Order Info */}
          <div className="grid grid-cols-2 gap-4 mb-8">
            <div>
              <p className="text-gray-600">Order Number</p>
              <p className="text-xl font-semibold">{order.order_number}</p>
            </div>
            <div>
              <p className="text-gray-600">Status</p>
              <p className="text-xl font-semibold">
                <span className="px-3 py-1 rounded-full bg-blue-100 text-blue-800">
                  {order.status}
                </span>
              </p>
            </div>
            <div>
              <p className="text-gray-600">Payment Status</p>
              <p className="text-xl font-semibold">
                <span className={`px-3 py-1 rounded-full ${order.payment_status === 'paid' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'}`}>
                  {order.payment_status}
                </span>
              </p>
            </div>
            <div>
              <p className="text-gray-600">Order Date</p>
              <p className="text-xl font-semibold">{new Date(order.created_at).toLocaleDateString()}</p>
            </div>
          </div>

          {/* Shipping Info */}
          {order.shipping_address && (
            <div className="mb-8 pb-8 border-b">
              <h2 className="text-lg font-bold mb-4">Shipping Address</h2>
              <div className="text-gray-600">
                <p>{order.shipping_address}</p>
                <p>{order.shipping_city}, {order.shipping_country} {order.shipping_postal_code}</p>
              </div>
            </div>
          )}

          {/* Order Items */}
          <div className="mb-8">
            <h2 className="text-lg font-bold mb-4">Order Items</h2>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="border-b">
                  <tr>
                    <th className="text-left py-2">Product</th>
                    <th className="text-right py-2">Price</th>
                    <th className="text-right py-2">Quantity</th>
                    <th className="text-right py-2">Total</th>
                  </tr>
                </thead>
                <tbody>
                  {order.items.map(item => (
                    <tr key={item.id} className="border-b hover:bg-gray-50">
                      <td className="py-4">{item.product_name}</td>
                      <td className="text-right">${item.price.toFixed(2)}</td>
                      <td className="text-right">{item.quantity}</td>
                      <td className="text-right font-semibold">${item.total.toFixed(2)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* Order Total */}
          <div className="text-right pb-8 border-b">
            <p className="text-lg mb-2">
              <span className="text-gray-600">Subtotal:</span>
              <span className="ml-4">${order.total_amount.toFixed(2)}</span>
            </p>
            <p className="text-2xl font-bold">
              <span className="text-gray-600">Total:</span>
              <span className="ml-4">${order.total_amount.toFixed(2)}</span>
            </p>
          </div>

          {/* Actions */}
          <div className="mt-8 flex gap-4">
            <a href="/" className="flex-1 bg-gray-600 text-white py-2 rounded-lg hover:bg-gray-700 text-center">
              Continue Shopping
            </a>
            <a href="/orders" className="flex-1 bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 text-center">
              View All Orders
            </a>
          </div>
        </div>
      </div>
    </div>
  )
}
