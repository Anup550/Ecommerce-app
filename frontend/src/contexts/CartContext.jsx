import { createContext, useState, useCallback } from 'react'
import { cartAPI } from '../api/client'

export const CartContext = createContext()

export function CartProvider({ children }) {
  const [cart, setCart] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const loadCart = useCallback(async () => {
    try {
      setLoading(true)
      setError(null)
      const response = await cartAPI.getCart()
      setCart(response.data.items || [])
    } catch (err) {
      setError(err.response?.data?.message || 'Failed to load cart')
    } finally {
      setLoading(false)
    }
  }, [])

  const addToCart = useCallback(async (productId, quantity = 1) => {
    try {
      setError(null)
      await cartAPI.addToCart({ product_id: productId, quantity })
      await loadCart()
    } catch (err) {
      const errorMsg = err.response?.data?.message || 'Failed to add to cart'
      setError(errorMsg)
      throw err
    }
  }, [loadCart])

  const updateCartItem = useCallback(async (cartItemId, quantity) => {
    try {
      setError(null)
      await cartAPI.updateCartItem(cartItemId, { quantity })
      await loadCart()
    } catch (err) {
      const errorMsg = err.response?.data?.message || 'Failed to update cart'
      setError(errorMsg)
      throw err
    }
  }, [loadCart])

  const removeFromCart = useCallback(async (cartItemId) => {
    try {
      setError(null)
      await cartAPI.removeFromCart(cartItemId)
      await loadCart()
    } catch (err) {
      const errorMsg = err.response?.data?.message || 'Failed to remove from cart'
      setError(errorMsg)
      throw err
    }
  }, [loadCart])

  const clearCart = useCallback(async () => {
    try {
      setError(null)
      await cartAPI.clearCart()
      setCart([])
    } catch (err) {
      const errorMsg = err.response?.data?.message || 'Failed to clear cart'
      setError(errorMsg)
      throw err
    }
  }, [])

  const value = {
    cart,
    loading,
    error,
    loadCart,
    addToCart,
    updateCartItem,
    removeFromCart,
    clearCart,
    itemCount: cart.reduce((sum, item) => sum + item.quantity, 0),
    totalPrice: cart.reduce((sum, item) => sum + (item.product.price * item.quantity), 0),
  }

  return (
    <CartContext.Provider value={value}>
      {children}
    </CartContext.Provider>
  )
}
