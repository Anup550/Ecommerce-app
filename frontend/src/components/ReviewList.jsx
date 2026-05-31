import { useState } from 'react'
import { reviewAPI } from '../api/client'
import { useAuth } from '../hooks/useCustomHooks'

export default function ReviewList({ reviews, onReviewDeleted }) {
  const { user } = useAuth()
  const [deleting, setDeleting] = useState(null)

  const handleDelete = async (reviewId) => {
    if (!window.confirm('Are you sure you want to delete this review?')) return

    setDeleting(reviewId)
    try {
      await reviewAPI.deleteReview(reviewId)
      onReviewDeleted()
    } catch (err) {
      alert(err.response?.data?.message || 'Failed to delete review')
    } finally {
      setDeleting(null)
    }
  }

  if (reviews.length === 0) {
    return <p className="text-gray-600">No reviews yet. Be the first to review!</p>
  }

  return (
    <div className="space-y-4">
      {reviews.map(review => (
        <div key={review.id} className="border-b pb-4">
          <div className="flex items-start justify-between mb-2">
            <div>
              <p className="font-semibold text-gray-900">{review.username}</p>
              <p className="text-sm text-gray-600">
                {new Date(review.created_at).toLocaleDateString()}
              </p>
            </div>
            {user?.id === review.user_id && (
              <button
                onClick={() => handleDelete(review.id)}
                disabled={deleting === review.id}
                className="text-red-600 hover:text-red-800 text-sm disabled:text-gray-400"
              >
                {deleting === review.id ? 'Deleting...' : 'Delete'}
              </button>
            )}
          </div>

          <div className="mb-2">
            <div className="text-yellow-400 text-sm">
              {'★'.repeat(review.rating)}{'☆'.repeat(5 - review.rating)}
            </div>
          </div>

          {review.title && (
            <p className="font-medium text-gray-900 mb-1">{review.title}</p>
          )}

          <p className="text-gray-700 mb-2">{review.comment}</p>

          {review.is_verified_purchase && (
            <p className="text-xs text-green-600 font-medium">✓ Verified Purchase</p>
          )}
        </div>
      ))}
    </div>
  )
}
