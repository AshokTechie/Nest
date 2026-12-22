import { render, screen } from '@testing-library/react'
import {
  MentorshipDetailSkeleton,
  MentorshipFormSkeleton,
  MentorshipListSkeleton,
} from 'components/skeletons/MentorshipSkeletons'

describe('MentorshipSkeletons', () => {
  it('renders MentorshipListSkeleton with accessible loading attributes', () => {
    render(<MentorshipListSkeleton />)
    const status = screen.getByRole('status', { name: 'Loading mentorship programs' })
    expect(status).toHaveAttribute('aria-busy', 'true')
    expect(status).toHaveAttribute('aria-live', 'polite')
  })

  it('renders MentorshipDetailSkeleton with accessible loading attributes', () => {
    render(<MentorshipDetailSkeleton />)
    const status = screen.getByRole('status', { name: 'Loading mentorship details' })
    expect(status).toHaveAttribute('aria-busy', 'true')
    expect(status).toHaveAttribute('aria-live', 'polite')
  })

  it('renders MentorshipFormSkeleton with accessible loading attributes', () => {
    render(<MentorshipFormSkeleton />)
    const status = screen.getByRole('status', { name: 'Loading mentorship form' })
    expect(status).toHaveAttribute('aria-busy', 'true')
    expect(status).toHaveAttribute('aria-live', 'polite')
  })
})
