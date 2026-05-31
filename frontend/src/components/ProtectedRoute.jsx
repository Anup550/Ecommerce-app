import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../hooks/useCustomHooks'

export default function ProtectedRoute({ children, adminOnly = false }) {
  const { isLoggedIn, isAdmin, loading } = useAuth()
  const navigate = useNavigate()
  const [verified, setVerified] = useState(false)

  useEffect(() => {
    if (!loading) {
      if (!isLoggedIn) {
        navigate('/login')
      } else if (adminOnly && !isAdmin) {
        navigate('/')
      } else {
        setVerified(true)
      }
    }
  }, [isLoggedIn, isAdmin, loading, adminOnly, navigate])

  if (loading || !verified) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-xl text-gray-600">Loading...</div>
      </div>
    )
  }

  return children
}
