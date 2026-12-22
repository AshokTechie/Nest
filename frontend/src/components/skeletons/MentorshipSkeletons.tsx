import { Skeleton } from '@heroui/skeleton'
import type React from 'react'

type MentorshipSkeletonProps = {
  label?: string
}

export const MentorshipListSkeleton: React.FC<MentorshipSkeletonProps> = ({
  label = 'Loading mentorship programs',
}) => (
  <output
    aria-live="polite"
    aria-busy="true"
    aria-label={label}
    className="block min-h-screen p-8 text-gray-600 dark:bg-[#212529] dark:text-gray-300"
  >
    <div className="mx-auto max-w-6xl">
      <div className="mb-8 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <Skeleton className="h-10 w-56 rounded-lg" />
        <Skeleton className="h-10 w-40 rounded-lg" />
      </div>
      <div className="mb-6 flex flex-wrap gap-3">
        <Skeleton className="h-10 w-full rounded-lg sm:w-64" />
        <Skeleton className="h-10 w-36 rounded-lg" />
      </div>
      <div className="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
        {[1, 2, 3, 4, 5, 6].map((item) => (
          <div
            key={`mentorship-card-${item}`}
            className="rounded-lg border border-gray-200 bg-white p-6 dark:border-gray-700 dark:bg-gray-800"
          >
            <Skeleton className="mb-3 h-6 w-3/4 rounded" />
            <Skeleton className="mb-2 h-4 w-full rounded" />
            <Skeleton className="mb-4 h-4 w-5/6 rounded" />
            <div className="flex items-center justify-between pt-2">
              <Skeleton className="h-6 w-20 rounded-full" />
              <Skeleton className="h-4 w-24 rounded" />
            </div>
          </div>
        ))}
      </div>
    </div>
  </output>
)

export const MentorshipDetailSkeleton: React.FC<MentorshipSkeletonProps> = ({
  label = 'Loading mentorship details',
}) => (
  <output
    aria-live="polite"
    aria-busy="true"
    aria-label={label}
    className="block min-h-screen p-8 text-gray-600 dark:bg-[#212529] dark:text-gray-300"
  >
    <div className="mx-auto max-w-6xl space-y-6">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
        <div className="space-y-3">
          <Skeleton className="h-9 w-64 rounded-lg sm:w-80" />
          <Skeleton className="h-4 w-48 rounded" />
        </div>
        <div className="flex gap-2">
          <Skeleton className="h-10 w-28 rounded-lg" />
          <Skeleton className="h-10 w-28 rounded-lg" />
        </div>
      </div>

      <div className="rounded-lg border border-gray-200 bg-white p-6 dark:border-gray-700 dark:bg-gray-800">
        <Skeleton className="mb-4 h-6 w-40 rounded" />
        <div className="space-y-2">
          <Skeleton className="h-4 w-full rounded" />
          <Skeleton className="h-4 w-full rounded" />
          <Skeleton className="h-4 w-2/3 rounded" />
        </div>
      </div>

      <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
        {[1, 2].map((section) => (
          <div
            key={`mentorship-detail-section-${section}`}
            className="rounded-lg border border-gray-200 bg-white p-6 dark:border-gray-700 dark:bg-gray-800"
          >
            <Skeleton className="mb-4 h-6 w-36 rounded" />
            <div className="space-y-3">
              {[1, 2, 3].map((row) => (
                <div
                  key={`mentorship-detail-row-${section}-${row}`}
                  className="flex items-center justify-between gap-4"
                >
                  <Skeleton className="h-4 w-1/2 rounded" />
                  <Skeleton className="h-6 w-20 rounded-full" />
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  </output>
)

export const MentorshipFormSkeleton: React.FC<MentorshipSkeletonProps> = ({
  label = 'Loading mentorship form',
}) => (
  <output
    aria-live="polite"
    aria-busy="true"
    aria-label={label}
    className="block min-h-screen p-8 text-gray-600 dark:bg-[#212529] dark:text-gray-300"
  >
    <div className="mx-auto max-w-4xl">
      <Skeleton className="mb-6 h-9 w-64 rounded-lg" />
      <div className="space-y-6 rounded-lg border border-gray-200 bg-white p-6 dark:border-gray-700 dark:bg-gray-800">
        {[1, 2, 3, 4].map((field) => (
          <div key={`mentorship-form-field-${field}`} className="space-y-2">
            <Skeleton className="h-4 w-32 rounded" />
            <Skeleton className="h-10 w-full rounded-lg" />
          </div>
        ))}
        <div className="space-y-2">
          <Skeleton className="h-4 w-32 rounded" />
          <Skeleton className="h-28 w-full rounded-lg" />
        </div>
        <div className="flex justify-end gap-3 pt-2">
          <Skeleton className="h-10 w-24 rounded-lg" />
          <Skeleton className="h-10 w-32 rounded-lg" />
        </div>
      </div>
    </div>
  </output>
)
