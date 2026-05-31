import { useEffect } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../hooks/useCustomHooks'
import { useCart } from '../hooks/useCustomHooks'

export default function Header() {
  const { user, logout, isLoggedIn } = useAuth()
  const { itemCount, loadCart } = useCart()
  const navigate = useNavigate()

  useEffect(() => {
    if (isLoggedIn) {
      loadCart()
    }
  }, [isLoggedIn])

  const handleLogout = () => {
    logout()
    navigate('/')
  }

  return (
    <header className="bg-white shadow">
      <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
        {/* Logo */}
        <Link to="/" className="text-2xl font-bold text-blue-600">
          E-Store
        </Link>

        {/* Navigation */}
        <nav className="flex items-center gap-6">
          <Link to="/" className="text-gray-700 hover:text-blue-600">
            Products
          </Link>

          {isLoggedIn && (
            <>
              <Link to="/orders" className="text-gray-700 hover:text-blue-600">
                Orders
              </Link>

              {user?.is_admin && (
                <Link to="/admin" className="text-gray-700 hover:text-blue-600">
                  Admin Panel
                </Link>
              )}
            </>
          )}
        </nav>

        {/* Right Side */}
        <div className="flex items-center gap-6">
          {/* Cart */}
          {isLoggedIn && (
            <Link to="/cart" className="relative">
              <div className="text-2xl">🛒</div>
              {itemCount > 0 && (
                <span className="absolute -top-2 -right-2 bg-red-600 text-white text-xs rounded-full w-5 h-5 flex items-center justify-center">
                  {itemCount}
                </span>
              )}
            </Link>
          )}

          {/* Auth */}
          {isLoggedIn ? (
            <div className="flex items-center gap-4">
              <span className="text-gray-700">{user?.username}</span>
              <button
                onClick={handleLogout}
                className="px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700"
              >
                Logout
              </button>
            </div>
          ) : (
            <div className="flex items-center gap-2">
              <Link
                to="/login"
                className="px-4 py-2 text-blue-600 hover:bg-blue-50 rounded-lg"
              >
                Login
              </Link>
              <Link
                to="/register"
                className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
              >
                Register
              </Link>
            </div>
          )}
        </div>
      </div>
    </header>
  )
}
