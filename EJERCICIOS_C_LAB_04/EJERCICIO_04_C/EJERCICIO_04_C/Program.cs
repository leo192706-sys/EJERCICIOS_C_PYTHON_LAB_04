using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace EJERCICIO_04_C
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Console.Write("Ingrese la categoría (A, B, C): ");
            string categoria = Console.ReadLine().ToUpper();

            Console.Write("Ingrese los años de servicio: ");
            int anios = int.Parse(Console.ReadLine());

            Console.Write("Ingrese las horas trabajadas: ");
            double horas = double.Parse(Console.ReadLine());

            double tarifa = 0;

            // Determinar tarifa por categoría
            if (categoria == "A")
            {
                tarifa = 33.50;
            }
            else if (categoria == "B")
            {
                tarifa = 29.80;
            }
            else if (categoria == "C")
            {
                tarifa = 25.70;
            }
            else
            {
                Console.WriteLine("Categoría no válida");
                return;
            }

            // Sueldo base
            double sueldoBase = horas * tarifa;

            double bonificacion;

            // Condición anidada para bonificación según años
            if (anios <= 3)
            {
                bonificacion = 0.00;
            }
            else if (anios <= 10)
            {
                bonificacion = 0.10;
            }
            else if (anios <= 17)
            {
                bonificacion = 0.20;
            }
            else
            {
                bonificacion = 0.30;
            }

            // Cálculos finales
            double montoBono = sueldoBase * bonificacion;
            double sueldoFinal = sueldoBase + montoBono;

            // Resultados
            Console.WriteLine($"Sueldo base: S/. {sueldoBase:F2}");
            Console.WriteLine($"Bonificación: S/. {montoBono:F2}");
            Console.WriteLine($"Sueldo final: S/. {sueldoFinal:F2}");
        }
    }
}
