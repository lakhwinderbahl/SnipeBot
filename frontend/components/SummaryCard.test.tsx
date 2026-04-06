import { render, screen } from '@testing-library/react';
import { SummaryCard } from './SummaryCard';

describe('SummaryCard', () => {
  it('renders label and value', () => {
    render(<SummaryCard label="Total" value={42} />);
    expect(screen.getByText('Total')).toBeDefined();
    expect(screen.getByText('42')).toBeDefined();
  });
});
