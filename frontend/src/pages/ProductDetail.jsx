import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { productAPI, reviewAPI } from '../api/client'
import { useCart } from '../hooks/useCustomHooks'
import ReviewForm from '../components/ReviewForm'
import ReviewList from '../components/ReviewList'

export default function ProductDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { addToCart } = useCart()
  const [product, setProduct] = useState(null)
  const [reviews, setReviews] = useState([])
  const [quantity, setQuantity] = useState(1)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [addingToCart, setAddingToCart] = useState(false)

  useEffect(() => {
    loadProduct()
    loadReviews()
  }, [id])

  const loadProduct = async () => {
    try {
      setLoading(true)
      const response = await productAPI.getProduct(id)
      setProduct(response.data)
    } catch (err) {
      setError('Failed to load product')
      setTimeout(() => navigate('/'), 2000)
    } finally {
      setLoading(false)
    }
  }

  const loadReviews = async () => {
    try {
      const response = await reviewAPI.getProductReviews(id)
      setReviews(response.data.reviews)
    } catch (err) {
      console.error('Error loading reviews:', err)
    }
  }

  const handleAddToCart = async () => {
    try {
      setAddingToCart(true)
      await addToCart(product.id, quantity)
      alert('Product added to cart!')
      setQuantity(1)
    } catch (err) {
      alert(err.response?.data?.message || 'Failed to add to cart')
    } finally {
      setAddingToCart(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p className="text-lg text-gray-600">Loading...</p>
      </div>
    )
  }

  if (error || !product) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p className="text-lg text-red-600">{error || 'Product not found'}</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-7xl mx-auto px-4">
        {/* Product Details */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 bg-white rounded-lg shadow p-8 mb-8">
          {/* Image */}
          <div>
            <img
              src={product.image_url}
              alt={product.name}
              className="w-full h-96 object-cover rounded-lg"
            />
          </div>

          {/* Info */}
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">{product.name}</h1>
            
            <div className="flex items-center gap-2 mb-4">
              <div className="text-yellow-400">
                {'★'.repeat(Math.round(product.rating))}{'☆'.repeat(5 - Math.round(product.rating))}
              </div>
              <span className="text-gray-600">({product.rating}/5)</span>
            </div>

            <p className="text-gray-600 mb-6">{product.description}</p>

            <div className="mb-6">
              <p className="text-3xl font-bold text-blue-600">${product.price.toFixed(2)}</p>
              {product.original_price && (
                <p className="text-lg text-gray-500 line-through">${product.original_price.toFixed(2)}</p>
              )}
            </div>

            <div className="mb-6">
              <p className="text-sm font-medium text-gray-700">Category: <span className="text-gray-900">{product.category}</span></p>
              <p className="text-sm font-medium text-gray-700 mt-2">
                Stock: <span className={product.stock > 0 ? 'text-green-600' : 'text-red-600'}>
                  {product.stock > 0 ? `${product.stock} available` : 'Out of stock'}
                </span>
              </p>
            </div>

            <div className="flex gap-4 mb-6">
              <div className="flex items-center gap-2 border border-gray-300 rounded-lg">
                <button
                  onClick={() => setQuantity(Math.max(1, quantity - 1))}
                  className="px-3 py-2 hover:bg-gray-100"
                >
                  -
                </button>
                <span className="px-4 py-2">{quantity}</span>
                <button
                  onClick={() => setQuantity(quantity + 1)}
                  className="px-3 py-2 hover:bg-gray-100"
                >
                  +
                </button>
              </div>
              <button
                onClick={handleAddToCart}
                disabled={product.stock === 0 || addingToCart}
                className="flex-1 bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 disabled:bg-gray-400"
              >
                {addingToCart ? 'Adding...' : 'Add to Cart'}
              </button>
            </div>
          </div>
        </div>

        {/* Reviews Section */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="md:col-span-2">
            <div className="bg-white rounded-lg shadow p-8">
              <h2 className="text-2xl font-bold mb-6">Reviews</h2>
              <ReviewList reviews={reviews} onReviewDeleted={loadReviews} />
            </div>
          </div>

          <div>
            <div className="bg-white rounded-lg shadow p-8">
              <ReviewForm productId={product.id} onReviewCreated={loadReviews} />
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
