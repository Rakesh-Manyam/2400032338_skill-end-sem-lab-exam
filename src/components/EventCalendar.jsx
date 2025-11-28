import React from 'react'

const sampleEvents = [
  { id: 1, date: '2025-12-01', title: 'Semester End Party' },
  { id: 2, date: '2026-01-15', title: 'Orientation' },
]

export default function EventCalendar() {
  return (
    <section className="event-calendar">
      <h2>Event Calendar</h2>
      <ul>
        {sampleEvents.map(e => (
          <li key={e.id}>{e.date} — {e.title}</li>
        ))}
      </ul>
    </section>
  )
}
