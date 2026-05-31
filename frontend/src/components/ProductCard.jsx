import { Link } from 'react-router-dom'

export default function ProductCard({ product }) {
  return (
    <Link to={`/products/${product.id}`}>
      <div className="bg-white rounded-lg shadow hover:shadow-lg transition-shadow h-full overflow-hidden">
        <div className="aspect-square overflow-hidden bg-gray-100">
          <img
            src={product.image_url}
            alt={product.name}
            className="w-full h-full object-cover hover:scale-105 transition-transform"
          />
        </div>

        <div className="p-4">
          <h3 className="font-semibold text-gray-900 line-clamp-2 min-h-14">{product.name}</h3>

          <div className="flex items-center gap-2 my-2">
            <div className="text-sm text-yellow-400">
              {'★'.repeat(Math.round(product.rating))}{'☆'.repeat(5 - Math.round(product.rating))}
            </div>
            <span className="text-xs text-gray-600">({product.rating})</span>
          </div>

          <div className="mb-4">
            <p className="text-lg font-bold text-blue-600">${product.price.toFixed(2)}</p>
            {product.original_price && (
              <p className="text-sm text-gray-500 line-through">${product.original_price.toFixed(2)}</p>
            )}
          </div>

          <p className="text-xs text-gray-600 mb-3">
            {product.stock > 0 ? `${product.stock} in stock` : 'Out of stock'}
          </p>

          <button className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition-colors">
            View Details
          </button>
        </div>
      </div>
    </Link>
  )
}
