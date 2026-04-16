#include <pybind11/pybind11.h>

namespace py = pybind11;

struct Rect {
    int x;
    int y;
    int w;
    int h;
};


long long liner_mul(long long a, long long b, long long ran){
	long long res = 0;
	for (long long i = 0; i<ran; i++){
		res += a * b * i;
	}
	return res;
}

PYBIND11_MODULE(fastloop, m){
	m.doc() = "fast loop";
	m.def("liner_mul", &liner_mul, "very fast !!!");
	py::class_<Rect>(m, "Rect")
	    .def(py::init<>()) // Rect()
	    .def_readwrite("x", &Rect::x)
	    .def_readwrite("y", &Rect::y)
	    .def_readwrite("w", &Rect::w)
	    .def_readwrite("h", &Rect::h);

}
