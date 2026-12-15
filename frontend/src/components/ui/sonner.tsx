import { Toaster as Sonner, type ToasterProps } from "sonner"
import { CircleCheckIcon, InfoIcon, TriangleAlertIcon, OctagonXIcon, Loader2Icon } from "lucide-react"

const Toaster = ({ ...props }: ToasterProps) => {
  return (
    <Sonner
      theme="light"
      className="toaster group"
      icons={{
        success: <CircleCheckIcon className="size-4 text-[var(--iter)]" />,
        info: <InfoIcon className="size-4 text-[var(--iter)]" />,
        warning: <TriangleAlertIcon className="size-4 text-[var(--rec-text)]" />,
        error: <OctagonXIcon className="size-4 text-[var(--error)]" />,
        loading: <Loader2Icon className="size-4 animate-spin text-[var(--ink)]" />,
      }}
      style={
        {
          "--normal-bg": "#ffffff",
          "--normal-text": "#121c33",
          "--normal-border": "#dce1eb",
          "--border-radius": "14px",
        } as React.CSSProperties
      }
      toastOptions={{
        style: {
          fontFamily: '"Plus Jakarta Sans", ui-sans-serif, system-ui, sans-serif',
        },
      }}
      {...props}
    />
  )
}

export { Toaster }
