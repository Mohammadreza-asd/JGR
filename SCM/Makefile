PROG  =  SCM

SOURCES = \
        mod_kinds.f90 \
	minpack.f90 \
	quadpack.f90 \
	SCM.f90

OBJS  = $(SOURCES:.f90=.o)

CC = cc
CFLAGS = -O

F90 = gfortran
LIB = /usr/lib/x86_64-linux-gnu/
INC = /usr/include

COPT = -cpp -D__gfortran -DMPI_REAL=MPI_DOUBLE_PRECISION -DMPI_2REAL=MPI_2DOUBLE_PRECISION -D__netcdf -D__netcdf4
F90FLAGS = -Ofast -ffree-line-length-none -I$(INC)
LDFLAGS  = -Ofast -ffree-line-length-none \
	   -L/home/xni001/libs/pardiso -lpardiso600-GNU720-X86-64 \
           -L$(LIB) -lnetcdff -lnetcdf -fopenmp -lpthread -lm
	   

all: $(PROG)

%.o: %.f90
	$(F90) $(COPT) $(F90FLAGS) -o $@ -c $<

$(PROG): $(OBJS)
	$(F90) -o $(PROG) $(OBJS) $(LDFLAGS)

clean:  
	rm -f $(PROG) $(OBJS) *.mod *.smod *.i *.lst *.nc


SCM.o: \
	minpack.o \
	mod_kinds.o
quadpack.o: \
        mod_kinds.o

