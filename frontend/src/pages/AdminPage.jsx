import { useEffect, useState } from 'react'
import { orderAPI } from '../api/client'

function AdminPage() {
  const [orders, setOrders] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchOrders()
  }, [])

  const fetchOrders = async () => {
    try {
      const response = await orderAPI.getAllOrders()
      setOrders(response.data.orders || [])
    } catch (error) {
      console.error('Error fetching orders:', error)
    } finally {
      setLoading(false)
    }
  }

  const updateStatus = async (orderId, status) => {
    try {
      await orderAPI.updateOrderStatus(orderId, {
        status,
      })

      fetchOrders()
    } catch (error) {
      console.error('Error updating status:', error)
    }
  }

  if (loading) {
    return <h2 className="text-center mt-5">Loading...</h2>
  }

  
return (
  <div className="container mx-auto p-6">
    <h1 className="text-3xl font-bold mb-6">
      Admin Dashboard
    </h1>

    <div className="overflow-x-auto">
      <table className="min-w-full border border-gray-300">
        <thead className="bg-gray-200">
          <tr>
            <th className="p-3 border">Order ID</th>
            <th className="p-3 border">User</th>
            <th className="p-3 border">Total</th>
            <th className="p-3 border">Status</th>
            <th className="p-3 border">Payment</th>
            <th className="p-3 border">Action</th>
          </tr>
        </thead>

        <tbody>
          {orders.map((order) => (
            <tr key={order.id}>
              <td className="p-3 border">
                {order.order_number}
              </td>

              <td className="p-3 border">
                {order.user?.name ||
                  order.user?.email ||
                  'User'}
              </td>

              <td className="p-3 border">
                ${order.total_amount}
              </td>

              <td className="p-3 border">
                {order.status}
              </td>

              <td className="p-3 border">
                {order.payment_status}
              </td>

              <td className="p-3 border">
                <select
                  className="border p-2 rounded"
                  value={order.status}
                  onChange={(e) =>
                    updateStatus(
                      order.id,
                      e.target.value
                    )
                  }
                >
                  <option value="pending">
                    Pending
                  </option>

                  <option value="processing">
                    Processing
                  </option>

                  <option value="shipped">
                    Shipped
                  </option>

                  <option value="delivered">
                    Delivered
                  </option>

                  <option value="cancelled">
                    Cancelled
                  </option>
                </select>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  </div>
)
}

export default AdminPage